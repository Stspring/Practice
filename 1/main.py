
from sss import Hexagon

def main():
    side_length = float(input("Введите длину стороны шестиугольника: "))
    hexagon = Hexagon(side_length)

    r_circ, area_circ = hexagon.desc_circ()
    print(f"Радиус описанной окружности: {r_circ}, Площадь: {area_circ}")

    r_insc, area_insc = hexagon.insc_circ()
    print(f"Радиус вписанной окружности: {r_insc}, Площадь: {area_insc}")

    area, perimeter = hexagon.hex_properties()
    print(f"Площадь шестиугольника: {area}, Периметр: {perimeter}")

    hexagon.draw()

if __name__ == "__main__":
    main()
