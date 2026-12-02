"""Бортовой калькулятор грузового корабля «Космический курьер»."""


def divide(cargo_kg: float, ships: int) -> float:
    """Сколько килограммов груза получит каждый корабль."""
    if cargo_kg < 0 or ships < 0:
        raise ValueError("Масса и число кораблей должны быть неотрицательными")
    return cargo_kg / ships


def trips_needed(crates: int, capacity: int) -> int:
    """Сколько рейсов нужно для перевозки целых ящиков."""
    if crates < 0 or capacity <= 0:
        raise ValueError("Проверьте число ящиков и вместимость корабля")
    full_trips, remaining = divmod(crates, capacity)
    if remaining:
        return full_trips + 1
    return full_trips


def delivery_reward(crates: int, fragile: bool) -> int:
    """Оплата в кредитах. Обычный ящик стоит 10, хрупкий — 15."""
    if crates < 0:
        raise ValueError("Число ящиков должно быть неотрицательным")
    rate = 15 if fragile else 10
    return crates * rate
