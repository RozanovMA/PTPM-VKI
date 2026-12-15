import unittest

from src.triangle import TriangleType, CoordinatesOfVertices


class TestTriangleType(unittest.TestCase):

    # Проверка равностороннего треугольника
    def test_equilateral_triangle(self):
        self.assertEqual(
            TriangleType(5, 5, 5),
            "Равносторонний"
        )

    # Проверка равнобедренного треугольника
    def test_isosceles_triangle(self):
        self.assertEqual(
            TriangleType(5, 5, 3),
            "Равнобедренный"
        )

    # Проверка разностороннего треугольника
    def test_scalene_triangle(self):
        self.assertEqual(
            TriangleType(3, 4, 5),
            "Разносторонний"
        )

    # Проверка отрицательных сторон
    def test_negative_sides(self):
        self.assertEqual(
            TriangleType(-1, 4, 5),
            "Не треугольник"
        )

    # Проверка нулевой стороны
    def test_zero_side(self):
        self.assertEqual(
            TriangleType(0, 4, 5),
            "Не треугольник"
        )

    # Проверка невозможного треугольника
    def test_invalid_triangle(self):
        self.assertEqual(
            TriangleType(1, 2, 10),
            "Не треугольник"
        )

    # Проверка граничного случая
    def test_degenerate_triangle(self):
        self.assertEqual(
            TriangleType(2, 3, 5),
            "Не треугольник"
        )


class TestCoordinatesOfVertices(unittest.TestCase):

    # Проверка координат треугольника 3-4-5
    def test_right_triangle_coordinates(self):
        expected = [
            (5, 5),
            (72, 5),
            (5, 95)
        ]

        self.assertEqual(
            CoordinatesOfVertices(3, 4, 5),
            expected
        )

    # Проверка координат равностороннего треугольника
    def test_equilateral_coordinates(self):
        coordinates = CoordinatesOfVertices(5, 5, 5)

        self.assertEqual(len(coordinates), 3)

        for point in coordinates:
            self.assertGreaterEqual(point[0], 0)
            self.assertLessEqual(point[0], 100)
            self.assertGreaterEqual(point[1], 0)
            self.assertLessEqual(point[1], 100)

    # Проверка координат равнобедренного треугольника
    def test_isosceles_coordinates(self):
        coordinates = CoordinatesOfVertices(5, 5, 3)

        self.assertEqual(len(coordinates), 3)

        for point in coordinates:
            self.assertEqual(len(point), 2)
            self.assertIsInstance(point[0], int)
            self.assertIsInstance(point[1], int)

    # Проверка отрицательных сторон
    def test_negative_coordinates(self):
        expected = [(-1, -1), (-1, -1), (-1, -1)]

        self.assertEqual(
            CoordinatesOfVertices(-1, 4, 5),
            expected
        )

    # Проверка нулевой стороны
    def test_zero_coordinates(self):
        expected = [(-1, -1), (-1, -1), (-1, -1)]

        self.assertEqual(
            CoordinatesOfVertices(0, 4, 5),
            expected
        )

    # Проверка невозможного треугольника
    def test_invalid_coordinates(self):
        expected = [(-1, -1), (-1, -1), (-1, -1)]

        self.assertEqual(
            CoordinatesOfVertices(1, 2, 10),
            expected
        )

if __name__ == "__main__":
    unittest.main()