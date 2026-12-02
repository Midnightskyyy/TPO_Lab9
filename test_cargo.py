import unittest

from cargo import delivery_reward, divide, trips_needed


class CargoTests(unittest.TestCase):
    def test_divide(self):
        """Груз делится поровну между кораблями, включая дробный результат."""
        for kg, ships, expected in [(12, 3, 4), (5, 2, 2.5), (0, 3, 0)]:
            with self.subTest(kg=kg, ships=ships, expected=expected):
                self.assertEqual(divide(kg, ships), expected)

    def test_divide_by_zero(self):
        """При делении на ноль кораблей возникает ZeroDivisionError."""
        for kg in [12, 0]:
            with self.subTest(kg=kg):
                with self.assertRaises(ZeroDivisionError):
                    divide(kg, 0)

    def test_divide_invalid(self):
        """Отрицательная масса или отрицательное число кораблей вызывает ValueError."""
        for kg, ships in [(-1, 2), (10, -2)]:
            with self.subTest(kg=kg, ships=ships):
                with self.assertRaises(ValueError):
                    divide(kg, ships)

    def test_trips_needed(self):
        """Число рейсов учитывает пустой груз, полные рейсы и остаток ящиков."""
        for crates, capacity, expected in [(0, 4, 0), (1, 4, 1), (8, 4, 2), (9, 4, 3)]:
            with self.subTest(crates=crates, capacity=capacity, expected=expected):
                self.assertEqual(trips_needed(crates, capacity), expected)

    def test_trips_invalid(self):
        """Отрицательное число ящиков или вместимость меньше единицы вызывает ValueError."""
        for crates, capacity in [(-1, 4), (5, 0), (5, -2)]:
            with self.subTest(crates=crates, capacity=capacity):
                with self.assertRaises(ValueError):
                    trips_needed(crates, capacity)

    def test_delivery_reward(self):
        """Награда зависит от числа ящиков и хрупкости груза."""
        for crates, fragile, expected in [(3, False, 30), (3, True, 45), (0, True, 0)]:
            with self.subTest(crates=crates, fragile=fragile, expected=expected):
                self.assertEqual(delivery_reward(crates, fragile), expected)

    def test_reward_negative_crates(self):
        """Отрицательное число обычных или хрупких ящиков вызывает ValueError."""
        for crates, fragile in [(-1, False), (-10, True)]:
            with self.subTest(crates=crates, fragile=fragile):
                with self.assertRaises(ValueError):
                    delivery_reward(crates, fragile)

    
    def __str__(self):
        description = super().shortDescription()
        return f"\n{description}\n{super().__str__()}"

    def shortDescription(self):
        return None
