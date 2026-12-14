"""
Unit-тесты для фигур: круг, треугольник, квадрат, прямоугольник.

Тесты написаны «чёрным ящиком»: ожидаемые значения посчитаны вручную по
математическим формулам, а не подгонялись под поведение кода. Исходный код
фигур не изменяется.

Запуск из корня репозитория:
    python -m unittest discover -s tests -v
"""
import math
import unittest

# ---------------------------------------------------------------------------
# АДАПТЕР: как вызывать функции библиотеки geometric_lib (лабораторная по Git).
# Модули лежат в корне репозитория: circle.py, square.py, rectangle.py,
# triangle.py; у каждого есть функции area() и perimeter().
# Сигнатуры из задания:
#   circle.area(r), circle.perimeter(r)
#   square.area(a), square.perimeter(a)
#   rectangle.area(a, b), rectangle.perimeter(a, b)
#   triangle.area(a, h)          # a - основание, h - высота
#   triangle.perimeter(a, b, c)  # три стороны
# ---------------------------------------------------------------------------
import circle
import triangle
import square
import rectangle


def circle_perimeter(r):
    return circle.perimeter(r)


def circle_area(r):
    return circle.area(r)


def triangle_perimeter(a, b, c):
    return triangle.perimeter(a, b, c)


def triangle_area(base, height):
    return triangle.area(base, height)


def square_perimeter(a):
    return square.perimeter(a)


def square_area(a):
    return square.area(a)


def rectangle_perimeter(a, b):
    return rectangle.perimeter(a, b)


def rectangle_area(a, b):
    return rectangle.area(a, b)


# Что ожидается от программы при некорректных данных (отрицательные размеры,
# невозможный треугольник). Тесты написаны по здравому смыслу: такие данные
# должны отвергаться. Если код ошибку не выбрасывает — тест упадёт, и это
# результат тестирования (дефект), а не повод править тест.
INVALID = (ValueError, TypeError, ArithmeticError)


class CircleTestCase(unittest.TestCase):
    def test_unit_radius_perimeter(self):
        self.assertAlmostEqual(circle_perimeter(1), 2 * math.pi)

    def test_unit_radius_area(self):
        self.assertAlmostEqual(circle_area(1), math.pi)

    def test_integer_radius(self):
        self.assertAlmostEqual(circle_perimeter(5), 10 * math.pi)
        self.assertAlmostEqual(circle_area(5), 25 * math.pi)

    def test_float_radius(self):
        self.assertAlmostEqual(circle_perimeter(2.5), 5 * math.pi)
        self.assertAlmostEqual(circle_area(2.5), 6.25 * math.pi)

    def test_zero_radius(self):
        self.assertEqual(circle_perimeter(0), 0)
        self.assertEqual(circle_area(0), 0)

    def test_large_radius(self):
        self.assertAlmostEqual(circle_area(1000), math.pi * 1000 ** 2, places=3)

    def test_negative_radius_perimeter(self):
        with self.assertRaises(INVALID):
            circle_perimeter(-1)

    def test_negative_radius_area(self):
        with self.assertRaises(INVALID):
            circle_area(-1)


class TriangleTestCase(unittest.TestCase):
    """area(a, h) - основание и высота; perimeter(a, b, c) - три стороны."""

    def test_area_integer(self):
        self.assertAlmostEqual(triangle_area(6, 4), 12)

    def test_area_right_triangle_legs(self):
        # катеты 3 и 4 -> площадь 6
        self.assertAlmostEqual(triangle_area(3, 4), 6)

    def test_area_float(self):
        self.assertAlmostEqual(triangle_area(2.5, 4), 5.0)

    def test_area_zero_base(self):
        self.assertEqual(triangle_area(0, 5), 0)

    def test_area_zero_height(self):
        self.assertEqual(triangle_area(5, 0), 0)

    def test_area_base_and_height_are_interchangeable(self):
        self.assertAlmostEqual(triangle_area(3, 8), triangle_area(8, 3))

    def test_area_negative_base(self):
        with self.assertRaises(INVALID):
            triangle_area(-3, 4)

    def test_area_negative_height(self):
        with self.assertRaises(INVALID):
            triangle_area(3, -4)

    def test_perimeter_right_triangle(self):
        self.assertAlmostEqual(triangle_perimeter(3, 4, 5), 12)

    def test_perimeter_equilateral(self):
        self.assertAlmostEqual(triangle_perimeter(2, 2, 2), 6)

    def test_perimeter_float_sides(self):
        self.assertAlmostEqual(triangle_perimeter(1.5, 2.0, 2.5), 6.0)

    def test_perimeter_order_of_sides_does_not_matter(self):
        self.assertAlmostEqual(triangle_perimeter(3, 4, 5), triangle_perimeter(5, 3, 4))

    def test_perimeter_impossible_triangle(self):
        # 1 + 1 < 5: такого треугольника не существует
        with self.assertRaises(INVALID):
            triangle_perimeter(1, 1, 5)

    def test_perimeter_negative_side(self):
        with self.assertRaises(INVALID):
            triangle_perimeter(-3, 4, 5)


class SquareTestCase(unittest.TestCase):
    def test_integer_side(self):
        self.assertEqual(square_perimeter(4), 16)
        self.assertEqual(square_area(4), 16)

    def test_unit_side(self):
        self.assertEqual(square_perimeter(1), 4)
        self.assertEqual(square_area(1), 1)

    def test_float_side(self):
        self.assertAlmostEqual(square_perimeter(2.5), 10.0)
        self.assertAlmostEqual(square_area(2.5), 6.25)

    def test_zero_side(self):
        self.assertEqual(square_perimeter(0), 0)
        self.assertEqual(square_area(0), 0)

    def test_large_side(self):
        self.assertEqual(square_area(10 ** 6), 10 ** 12)

    def test_negative_side_perimeter(self):
        with self.assertRaises(INVALID):
            square_perimeter(-2)

    def test_negative_side_area(self):
        with self.assertRaises(INVALID):
            square_area(-2)


class RectangleTestCase(unittest.TestCase):
    def test_zero_mul(self):
        self.assertEqual(rectangle_area(10, 0), 0)

    def test_square_mul(self):
        self.assertEqual(rectangle_area(10, 10), 100)

    def test_general_area(self):
        self.assertEqual(rectangle_area(3, 5), 15)

    def test_general_perimeter(self):
        self.assertEqual(rectangle_perimeter(3, 5), 16)

    def test_zero_perimeter(self):
        self.assertEqual(rectangle_perimeter(10, 0), 20)

    def test_float_sides(self):
        self.assertAlmostEqual(rectangle_area(1.5, 2.0), 3.0)
        self.assertAlmostEqual(rectangle_perimeter(1.5, 2.0), 7.0)

    def test_commutativity(self):
        self.assertEqual(rectangle_area(3, 7), rectangle_area(7, 3))
        self.assertEqual(rectangle_perimeter(3, 7), rectangle_perimeter(7, 3))

    def test_negative_side_area(self):
        with self.assertRaises(INVALID):
            rectangle_area(-3, 5)

    def test_negative_side_perimeter(self):
        with self.assertRaises(INVALID):
            rectangle_perimeter(3, -5)


if __name__ == "__main__":
    unittest.main()
