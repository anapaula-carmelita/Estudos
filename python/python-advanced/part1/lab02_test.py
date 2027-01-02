#  File name: lab02_test.py
#  Description: Unit tests for the Apple packaging lab
#  Author: Ana Paula da Silva Souza
#  Date: 2026-12-14
#  Version: 1.0
#  License: Apache
#

import random
import unittest
from lab02_apple import Apple


class TestApplePackaging(unittest.TestCase):
    def setUp(self):
        """Reseta as variáveis de classe antes de cada teste."""
        Apple.counter = 0
        Apple.weight_package = 0

    def test_class_and_instance_variables_update(self):
        a1 = Apple(0.3)
        a2 = Apple(0.45)

        self.assertEqual(a1.weight, 0.3)
        self.assertEqual(a2.weight, 0.45)
        self.assertEqual(Apple.counter, 2)
        self.assertAlmostEqual(Apple.weight_package, 0.75)

    def test_packaging_stops_within_limits(self):
        random.seed(42)
        while True:
            weight = random.uniform(0.2, 0.5)
            if weight + Apple.weight_package > 300 or Apple.counter >= 1000:
                break
            Apple(weight)

        self.assertLessEqual(Apple.counter, 1000)
        self.assertLessEqual(Apple.weight_package, 300)
        self.assertGreater(Apple.counter, 0)


if __name__ == "__main__":
    unittest.main()
