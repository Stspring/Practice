import math
import matplotlib.pyplot as mtp

class Hexagon:
    def __init__(self, side):
        self.side = side
        self.angle = math.pi / 3

    def desc_circ(self):
        r_circ = self.side
        area_circ = math.pi * r_circ**2
        return r_circ, area_circ

    def insc_circ(self):
        r_insc = (math.sqrt(3) / 2) * self.side
        area_insc = math.pi * r_insc**2
        return r_insc, area_insc

    def hex_properties(self):
        S_hex = (3 * math.sqrt(3) / 2) * self.side**2
        P_hex = 6 * self.side
        return S_hex, P_hex

    def draw(self):
        r_circ, _ = self.desc_circ()
        r_insc, _ = self.insc_circ()
        print(f"Радиус вписанной окружности: {r_insc:.2f}")
        x = [r_circ * math.cos(i * self.angle) for i in range(6)]
        y = [r_circ * math.sin(i * self.angle) for i in range(6)]
        x.append(x[0])
        y.append(y[0])

        fig, ax = mtp.subplots(figsize=(6, 6))
        ax.plot(x, y, markersize=10, label="Гексагон")

        circle_out = mtp.Circle((0, 0), r_circ, color='r', fill=False, label="Описанная окружность")
        ax.add_patch(circle_out)
        circle_in = mtp.Circle((0, 0), r_insc, color='g', fill=False, label="Вписанная окружность")
        ax.add_patch(circle_in)

        ax.axhline(0, color='black', linewidth=0.5)
        ax.axvline(0, color='black', linewidth=0.5)
        ax.grid(True, linestyle='--', linewidth=0.5)
        ax.set_aspect('equal')

        mtp.xlim(-r_circ - 1, r_circ + 1)
        mtp.ylim(-r_circ - 1, r_circ + 1)

        ax.legend()
        mtp.show()

    def __del__(self):
        pass
