import unittest
import circle
import rectangle
import square
import triangle


class CircleTestCase(unittest.TestCase):
    def test_area_1(self):
        self.assertAlmostEqual(
            circle.area(1), 3.141592653589793, places=9
        )

    def test_area_3(self):
        self.assertAlmostEqual(
            circle.area(3), 28.274333882308138, places=9
        )

    def test_area_0(self):
        self.assertAlmostEqual(circle.area(0), 0, places=9)

    def test_perimeter_1(self):
        self.assertAlmostEqual(
            circle.perimeter(1), 6.283185307179586, places=9
        )

    def test_perimeter_3(self):
        self.assertAlmostEqual(
            circle.perimeter(3), 18.84955592153876, places=9
        )

    def test_perimeter_0(self):
        self.assertAlmostEqual(
            circle.perimeter(0), 0, places=9
        )


class SquareTestCase(unittest.TestCase):
    def test_area_2(self):
        self.assertEqual(square.area(2), 4)

    def test_area_5(self):
        self.assertEqual(square.area(5), 25)

    def test_area_0(self):
        self.assertEqual(square.area(0), 0)

    def test_perimeter_2(self):
        self.assertEqual(square.perimeter(2), 8)

    def test_perimeter_5(self):
        self.assertEqual(square.perimeter(5), 20)

    def test_perimeter_0(self):
        self.assertEqual(square.perimeter(0), 0)


class RectangleTestCase(unittest.TestCase):
    def test_area_3_4(self):
        self.assertEqual(rectangle.area(3, 4), 12)

    def test_area_5_5(self):
        self.assertEqual(rectangle.area(5, 5), 25)

    def test_area_0_5(self):
        self.assertEqual(rectangle.area(0, 5), 0)

    def test_perimeter_3_4(self):
        self.assertEqual(rectangle.perimeter(3, 4), 14)

    def test_perimeter_5_5(self):
        self.assertEqual(rectangle.perimeter(5, 5), 20)

    def test_perimeter_0_5(self):
        self.assertEqual(rectangle.perimeter(0, 5), 10)


class TriangleTestCase(unittest.TestCase):
    def test_area_6_4(self):
        self.assertAlmostEqual(triangle.area(6, 4), 12)

    def test_area_5_3(self):
        self.assertAlmostEqual(triangle.area(5, 3), 7.5)

    def test_area_5_0(self):
        self.assertAlmostEqual(triangle.area(5, 0), 0)

    def test_perimeter_3_4_5(self):
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)

    def test_perimeter_5_5_6(self):
        self.assertEqual(triangle.perimeter(5, 5, 6), 16)

    def test_perimeter_6_8_10(self):
        self.assertEqual(triangle.perimeter(6, 8, 10), 24)


if __name__ == "__main__":
    unittest.main()