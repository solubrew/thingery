"""Unit tests for Thingery elements module"""
import unittest
from thingery.elements import ELEMENTS
from thingery.models import Element


class TestElements(unittest.TestCase):
    """Test cases for elements module"""

    def test_elements_exist(self):
        """Test that core elements exist (keyed by atomic number)"""
        # ELEMENTS is keyed by atomic number, not by symbol — that's
        # the standard chemistry convention and matches how the rest
        # of the codebase uses it. See thingery.elements.__init__.
        self.assertIn(1, ELEMENTS)   # Hydrogen
        self.assertIn(2, ELEMENTS)   # Helium
        self.assertIn(6, ELEMENTS)   # Carbon
        self.assertIn(7, ELEMENTS)   # Nitrogen
        self.assertIn(8, ELEMENTS)   # Oxygen

    def test_hydrogen_properties(self):
        """Test hydrogen element properties"""
        # ELEMENTS maps atomic number -> element class. Each class
        # is a dataclass with a no-arg __init__, so we instantiate
        # it to access the field data (name, number, atomic_mass).
        h = ELEMENTS[1]()
        self.assertEqual(h.name, "Hydrogen")
        self.assertEqual(h.atomic_number, 1)
        self.assertIsNotNone(h.atomic_mass)

    def test_carbon_properties(self):
        """Test carbon element properties"""
        c = ELEMENTS[6]()
        self.assertEqual(c.name, "Carbon")
        self.assertEqual(c.atomic_number, 6)

    def test_all_elements_have_symbol(self):
        """Test all elements have a symbol"""
        for atomic_number, element_cls in ELEMENTS.items():
            el = element_cls()
            self.assertIsNotNone(el.atomic_number)
            self.assertIsNotNone(el.name)
            self.assertIsNotNone(el.symbol)


class TestElement(unittest.TestCase):
    """Test cases for Element dataclass"""

    def test_element_creation(self):
        """Test creating an Element"""
        el = Element(
            name="Testium",
            symbol="Te",
            atomic_number=123,
            atomic_mass=123.45,
            category="synthetic",
            phase="solid",
            density=1.0,
            melting_point=300.0,
            boiling_point=400.0,
            electron_config="[Xe] 4f14 5d10 6p6 7s1",
        )
        self.assertEqual(el.name, "Testium")
        self.assertEqual(el.symbol, "Te")
        self.assertEqual(el.atomic_number, 123)


if __name__ == "__main__":
    unittest.main()
