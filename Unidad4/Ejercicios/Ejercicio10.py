import unittest
"""Convertir grados Celcius a Fahrenheit"""
def celcius_a_fahrenheit(celcius):
    return celcius * 9 / 5 + 32
class PruebaTemperatura(unittest.TestCase):
    def test_cero_grados(self):
        self.assertEqual(celcius_a_fahrenheit(0),32)
    def test_temperatura_decimal(self):
        self.assertAlmostEqual(celcius_a_fahrenheit(37.2), 98.96)