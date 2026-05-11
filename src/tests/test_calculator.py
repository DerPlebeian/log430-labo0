"""
Calculator app tests
SPDX - License - Identifier: LGPL - 3.0 - or -later
Auteurs : Gabriel C. Ullmann, Fabio Petrillo, 2025
"""

from calculator import Calculator
calculator = Calculator()

def test_app():
    welcome_message = calculator.get_hello_message()
    assert "== Calculatrice v1.0 ==" in welcome_message

def test_addition_1():
    assert calculator.addition(2, 3) == 5

def test_addition_2():
    assert calculator.addition(-2, 3) == 1

def test_subtraction_1():
    assert calculator.subtraction(3, 2) == 1

def test_subtraction_2():
    assert calculator.subtraction(-3, 2) == -5

def test_multiplication_1():
    assert calculator.multiplication(3, 5) == 15

def test_multiplication_2():
    assert calculator.multiplication(-3, -5) == 15

def test_division_1():
    assert calculator.division(15, 3) == 5

def test_division_2():
    calculator.division(15, 0)
    assert "Erreur : division par zéro"