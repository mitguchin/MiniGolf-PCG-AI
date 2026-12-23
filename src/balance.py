"""Python source for the balance browser module. Compile with build.py."""


def browser_module():

    def balance(t):
        t.pars = [3, 4, 3, 5, 4, 5, 3, 5, 4, 3, 5, 4, 5, 3, 4, 3, 5, 4]
        for [i, h] in t.holes.entries():
            h.par = t.pars[i]
            del h.E
            del h.Esd
        return t
