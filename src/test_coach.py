"""Python source for the test_coach browser module. Compile with build.py."""


def browser_module():
    for k in range(0, 200):
        arr: const = planPars(mulberry(k)) if k else tour.pars
        for i in range(0, 18, 6):
            if arr.slice(i, i + 6).sort().join("") != "334455":
                raise Error("par mix")
    strong: const = {"tests": 40, "misses": 0, "samples": 40, "bad": 0}
    weak: const = {"tests": 40, "misses": 32, "samples": 40, "bad": 22}
    for i in range(0, 18):
        a: const = profile(i, strong)
        b: const = profile(i, weak)
        if (a.angle >= b.angle or a.pace <= b.pace) or a.guide >= b.guide:
            raise Error("adaptation")
        if i >= 6 and profile(i - 6, strong).pace >= b.pace:
            raise Error("stage overlap")
        h: const = tour.holes[i]
        q: const = configure(h, strong)
        if configure(h, weak) != q:
            raise Error("changed mid-hole")
        if JSON.stringify(profile(i, {**strong, "strokes": 1, "par": 3})) != JSON.stringify(
            profile(i, {**strong, "strokes": 8, "par": 5})
        ):
            raise Error("score dependency")
    console.log("pass: mix, adaptation, stages, freeze, score independence")


if __name__ == "__main__":
    from run_checks import run

    run("test_coach")
