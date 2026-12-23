"""Python source for the honey browser module. Compile with build.py."""


def browser_module():

    def honey(base):
        tee: const = {"x": 108, "y": 522}
        cup: const = {"x": 324, "y": 522}

        def _callback_1(_arg_2):
            [mx, my, nx, ny, ph, flavor] = unpack(_arg_2)
            return {
                "mx": mx,
                "my": my,
                "nx": nx,
                "ny": ny,
                "ph": ph,
                "flavor": flavor,
                "reach": 52,
                "P": 5.6,
                "cell": [Math.floor((mx - 18 * nx) / 36), Math.floor((my - 18 * ny) / 36)],
            }

        bears: const = [
            [126, 216, 0, 1, 0.55, "HONEY"],
            [270, 216, 0, 1, 1.95, "CHOCOLATE"],
            [144, 378, -1, 0, 4.6, "CINNAMON"],
            [360, 378, -1, 0, 3.29, "CHOC CHIP"],
        ].map(_callback_1)

        def _callback_3(_, i):
            x: const = i % 12
            y: const = Math.floor(i / 12)
            return +((((x >= 2 and x <= 9) and y >= 6) and y <= 15) and ((y < 8 or x <= 3) or x >= 8))

        grid: const = Array.kw__from({"length": 240}, _callback_3).join("")
        return {
            **base,
            "idx": 13,
            "par": 3,
            "w": 2,
            "L": 3,
            "P": [tee, {"x": 108, "y": 252}, {"x": 324, "y": 252}, cup],
            "tee": tee,
            "cup": cup,
            "grid": grid,
            "lv": "0".repeat(240),
            "types": ["bear"],
            "sig": ["honey"],
            "bears": bears,
            "reserve": bears.map(lambda b: b.cell),
            "E": 3.5,
            "Esd": 1,
        }
