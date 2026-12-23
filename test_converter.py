import unittest

from converter import convert_length, convert_weight, convert_temperature


class TestUnitConverter(unittest.TestCase):
    def test_kilometres_to_metres(self):
        self.assertAlmostEqual(convert_length(2, "km", "m"), 2000)

    def test_inches_to_centimetres(self):
        self.assertAlmostEqual(convert_length(10, "inch", "cm"), 25.4)

    def test_grams_to_kilograms(self):
        self.assertAlmostEqual(convert_weight(500, "g", "kg"), 0.5)

    def test_pounds_to_kilograms(self):
        self.assertAlmostEqual(convert_weight(1, "lb", "kg"), 0.45359237)

    def test_celsius_to_fahrenheit(self):
        self.assertAlmostEqual(convert_temperature(100, "C", "F"), 212)

    def test_fahrenheit_to_celsius(self):
        self.assertAlmostEqual(convert_temperature(32, "F", "C"), 0)

    def test_kelvin_below_absolute_zero_is_rejected(self):
        with self.assertRaises(ValueError):
            convert_temperature(-0.01, "K", "C")

    def test_unknown_length_unit_is_rejected(self):
        with self.assertRaises(ValueError):
            convert_length(5, "mile", "km")

    def test_unknown_temperature_unit_is_rejected(self):
        with self.assertRaises(ValueError):
            convert_temperature(20, "C", "R")


if __name__ == "__main__":
    unittest.main()
