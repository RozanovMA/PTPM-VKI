import logging
import sys

logging.basicConfig(
    level=logging.INFO,
    filename="../triangle.log",
    filemode="w",
    encoding="utf-8",
    format="%(asctime)s - %(levelname)s - %(message)s")

def main():
    try:
        stringA = float(input())
        stringB = float(input())
        stringC = float(input())

        logging.info(
            f"Получены стороны: A={stringA}, B={stringB}, C={stringC}"
        )

    except ValueError:
        logging.error("Ошибка ввода: введено нечисловое значение")
        print("")
        print([(-2, -2), (-2, -2), (-2, -2)])
        return

    triangle_type = TriangleType(stringA, stringB, stringC)
    coordinates = CoordinatesOfVertices(stringA, stringB, stringC)

    print("Тип треугольника: " + triangle_type)
    print("Координаты треугольника:", coordinates)

    logging.info("Программа успешно завершила работу")


def TriangleType(stringA, stringB, stringC):

    logging.info("Начато определение типа треугольника")

    if stringA <= 0 or stringB <= 0 or stringC <= 0:
        logging.warning("Обнаружены неположительные стороны")
        return "Не треугольник"

    elif (stringA + stringB <= stringC or
          stringA + stringC <= stringB or
          stringB + stringC <= stringA):
        logging.warning("Треугольник не существует")
        return "Не треугольник"

    elif stringA == stringB == stringC:
        logging.info("Определён равносторонний треугольник")
        return "Равносторонний"

    elif stringA == stringB or stringA == stringC or stringB == stringC:
        logging.info("Определён равнобедренный треугольник")
        return "Равнобедренный"

    else:
        logging.info("Определён разносторонний треугольник")
        return "Разносторонний"


def CoordinatesOfVertices(stringA, stringB, stringC):

    logging.info("Начато вычисление координат вершин")

    if (stringA <= 0 or stringB <= 0 or stringC <= 0 or
            stringA + stringB <= stringC or
            stringA + stringC <= stringB or
            stringB + stringC <= stringA):

        logging.warning("Невозможно вычислить координаты")
        return [(-1, -1), (-1, -1), (-1, -1)]

    #Задаём координаты первых двух вершин
    x1, y1 = 0, 0
    x2, y2 = stringA, 0

    #Вычисляем координаты третьей вершины
    x3 = (stringA**2 + stringB**2 - stringC**2) / (2 * stringA)
    y3 = (stringB**2 - x3**2) ** 0.5

    logging.info(f"Вычислена третья вершина: x={x3}, y={y3}")

    #Масштабирование под поле 100x100
    min_x = min(0, x3)
    max_x = max(stringA, x3)

    width = max_x - min_x
    height = y3

    scale = 90 / max(width, height)

    #Формируем массив координат
    coordinates = [
        (int((x1 - min_x) * scale + 5), int(y1 * scale + 5)),
        (int((x2 - min_x) * scale + 5), int(y2 * scale + 5)),
        (int((x3 - min_x) * scale + 5), int(y3 * scale + 5))
    ]

    logging.info(f"Итоговые координаты: {coordinates}")

    return coordinates
