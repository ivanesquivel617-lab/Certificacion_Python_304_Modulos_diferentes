"""Generando una excepcion Ivan Esquivel Moreno"""
import unittest
from Edades import validar_edad
class TestValidarEdad(unittest.TestCase):
    def test_edad_valida(self):
        self.assertEqual(validar_edad(20), 20)
    def test_edad_negativa(self):
        with self.assertRaises(ValueError):
            validar_edad(-1)