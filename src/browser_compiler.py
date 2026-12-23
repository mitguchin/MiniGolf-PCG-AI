"""Compile the browser-facing Python subset to ES2020.

Modules use normal Python syntax and the browser's DOM and Three.js names.
Local annotations (const/let) preserve lexical scope. Browser intrinsics such
as new(), optional() and coalesce() are resolved here, not by CPython.
No JavaScript source fragments are accepted as statements.
"""

import ast
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
BINARY = {
    ast.Add: "+",
    ast.Sub: "-",
    ast.Mult: "*",
    ast.Div: "/",
    ast.Mod: "%",
    ast.Pow: "**",
    ast.BitOr: "|",
    ast.BitXor: "^",
    ast.BitAnd: "&",
    ast.LShift: "<<",
    ast.RShift: ">>",
    ast.Eq: "===",
    ast.NotEq: "!==",
    ast.Lt: "<",
    ast.Gt: ">",
    ast.LtE: "<=",
    ast.GtE: ">=",
}
UNARY = {ast.Not: "!", ast.USub: "-", ast.UAdd: "+", ast.Invert: "~"}


def name(s):
    return s[4:] if s.startswith("kw__") else s


class BrowserCompiler:
    def __init__(self):
        self.callbacks = {}

    def compile(self, module, folder=HERE):
        path = folder / (module + ".py")
        tree = ast.parse(path.read_text("utf8"), filename=str(path))
        fn = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "browser_module")
        self.callbacks = {
            n.name: n
            for n in ast.walk(fn)
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name.startswith("_callback_")
        }
        return self.block(fn.body, 0)

    def args(self, a):
        defaults = [None] * (len(a.args) - len(a.defaults)) + a.defaults
        return ", ".join(name(k.arg) + ("=" + self.expr(v) if v else "") for k, v in zip(a.args, defaults))

    def function(self, n, depth, callback=False):
        prefix = "async " if isinstance(n, ast.AsyncFunctionDef) else ""
        sig = "(" + self.args(n.args) + ")"
        header = sig + "=>" if callback else "function " + name(n.name) + sig
        return prefix + header + "{\n" + self.block(n.body, depth + 1) + "    " * depth + "}"

    def expr(self, n):
        e = self.expr
        if isinstance(n, ast.Constant):
            return json.dumps(n.value, ensure_ascii=False)
        if isinstance(n, ast.Name):
            if n.id in self.callbacks:
                return "(" + self.function(self.callbacks[n.id], 0, True) + ")"
            return name(n.id)
        if isinstance(n, ast.Lambda):
            return "((" + self.args(n.args) + ")=>(" + e(n.body) + "))"
        if isinstance(n, ast.Starred):
            return "..." + e(n.value)
        if isinstance(n, (ast.List, ast.Tuple)):
            return "[" + ", ".join(map(e, n.elts)) + "]"
        if isinstance(n, ast.Dict):
            fields = []
            for k, v in zip(n.keys, n.values):
                if k is None:
                    fields.append("..." + e(v))
                else:
                    key = e(k) if isinstance(k, ast.Constant) else "[" + e(k) + "]"
                    fields.append(key + ":" + e(v))
            return "({" + ", ".join(fields) + "})"
        if isinstance(n, ast.Await):
            return "(await " + e(n.value) + ")"
        if isinstance(n, (ast.Attribute, ast.Subscript)):
            base = n.value
            optional = is_call(base, "optional")
            obj = e(base.args[0] if optional else base)
            if isinstance(base, ast.Constant):
                obj = "(" + obj + ")"
            if isinstance(n, ast.Attribute):
                return obj + ("?." if optional else ".") + name(n.attr)
            return obj + ("?." if optional else "") + "[" + e(n.slice) + "]"
        if isinstance(n, ast.UnaryOp):
            return "(" + UNARY[type(n.op)] + e(n.operand) + ")"
        if isinstance(n, ast.BinOp):
            return "(" + e(n.left) + " " + BINARY[type(n.op)] + " " + e(n.right) + ")"
        if isinstance(n, ast.Compare) and len(n.ops) == 1:
            return "(" + e(n.left) + " " + BINARY[type(n.ops[0])] + " " + e(n.comparators[0]) + ")"
        if isinstance(n, ast.BoolOp):
            return "(" + (" && " if isinstance(n.op, ast.And) else " || ").join(map(e, n.values)) + ")"
        if isinstance(n, ast.IfExp):
            return "(" + e(n.test) + " ? " + e(n.body) + " : " + e(n.orelse) + ")"
        if isinstance(n, ast.Call):
            fn = n.func.id if isinstance(n.func, ast.Name) else ""
            args = list(map(e, n.args))
            if n.keywords:
                raise ValueError("Use a dictionary for named browser arguments")
            special = {
                "coalesce": "??",
                "unsigned_shift": ">>>",
                "loose_eq": "==",
                "loose_ne": "!=",
                "assign": "=",
                "set_default": "??=",
                "sequence": ",",
                "add_to": "+=",
                "subtract_from": "-=",
            }
            if fn in special:
                return "(" + (" " + special[fn] + " ").join(args) + ")"
            if fn in ("increment", "decrement", "pre_increment", "pre_decrement"):
                op = "++" if fn.endswith("increment") else "--"
                return "(" + (op + args[0] if fn.startswith("pre_") else args[0] + op) + ")"
            if fn == "construct":
                return "(new " + args[0] + "(" + ", ".join(args[1:]) + "))"
            if fn == "type_of":
                return "(typeof " + args[0] + ")"
            if fn == "optional_call":
                return args[0] + "?.(" + ", ".join(args[1:]) + ")"
            if fn == "interpolate":
                return (
                    "("
                    + " + ".join(v if i % 2 == 0 else "String(" + v + ")" for i, v in enumerate(args))
                    + ")"
                )
            return e(n.func) + "(" + ", ".join(args) + ")"
        raise ValueError(ast.dump(n)[:180])

    def block(self, body, depth):
        pad = "    " * depth
        return "".join(
            pad + self.stmt(n, depth) + "\n"
            for n in body
            if not isinstance(n, ast.Pass) and not getattr(n, "name", "").startswith("_callback_")
        )

    def stmt(self, n, depth):
        e = self.expr

        def suite(body):
            return "{\n" + self.block(body, depth + 1) + "    " * depth + "}"

        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
            return self.function(n, depth)
        if isinstance(n, ast.AnnAssign):
            kind = n.annotation.id
            if kind not in ("const", "let", "var"):
                raise ValueError(kind)
            return kind + " " + e(n.target) + (" = " + e(n.value) if n.value else "") + ";"
        if isinstance(n, ast.Assign):
            prefix = ""
            value = n.value
            if is_call(value, "unpack"):
                prefix = "const "
                value = value.args[0]
            return prefix + " = ".join(map(e, n.targets)) + " = " + e(value) + ";"
        if isinstance(n, ast.AugAssign):
            return e(n.target) + " " + BINARY[type(n.op)] + "= " + e(n.value) + ";"
        if isinstance(n, ast.Expr):
            if is_call(n.value, "label_break"):
                return "break " + n.value.args[0].value + ";"
            return e(n.value) + ";"
        if isinstance(n, ast.Return):
            return "return" + (" " + e(n.value) if n.value else "") + ";"
        if isinstance(n, ast.If):
            return (
                "if (" + e(n.test) + ") " + suite(n.body) + (" else " + suite(n.orelse) if n.orelse else "")
            )
        if isinstance(n, ast.While):
            return "while (" + e(n.test) + ") " + suite(n.body)
        if isinstance(n, ast.For):
            target = e(n.target)
            if is_call(n.iter, "range"):
                a = n.iter.args
                start = e(a[0]) if len(a) > 1 else "0"
                stop = e(a[1] if len(a) > 1 else a[0])
                stride = e(a[2]) if len(a) > 2 else "1"
                op = ">" if len(a) > 2 and isinstance(a[2], ast.UnaryOp) else "<"
                header = f"let {target}={start}; {target}{op}{stop}; {target}+={stride}"
            elif is_call(n.iter, "count_while"):
                start, condition, update = n.iter.args
                init = (
                    ""
                    if isinstance(start, ast.Constant) and start.value is None
                    else "let " + target + "=" + e(start)
                )
                header = init + "; " + e(condition.body) + "; " + e(update.body)
            else:
                header = "const " + target + " of " + e(n.iter)
            return "for (" + header + ") " + suite(n.body)
        if isinstance(n, ast.Try):
            out = "try " + suite(n.body)
            for h in n.handlers:
                out += " catch (" + name(h.name or "_error") + ") " + suite(h.body)
            if n.finalbody:
                out += " finally " + suite(n.finalbody)
            return out
        if isinstance(n, ast.Raise):
            return "throw " + e(n.exc) + ";"
        if isinstance(n, ast.Break):
            return "break;"
        if isinstance(n, ast.Continue):
            return "continue;"
        if isinstance(n, ast.With):
            ctx = n.items[0].context_expr
            if is_call(ctx, "scope"):
                return suite(n.body)
            if is_call(ctx, "label"):
                return ctx.args[0].value + ": " + suite(n.body)
        if isinstance(n, ast.Delete):
            return "delete " + e(n.targets[0]) + ";"
        raise ValueError(ast.dump(n)[:180])


def is_call(node, fn):
    return isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == fn


def browser(module, folder=HERE):
    return BrowserCompiler().compile(module, folder)
