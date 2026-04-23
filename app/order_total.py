def calculate_order_total(order_total, discount, delivery_cost):
    """
    Обчислює підсумкову вартість замовлення.

    order_total: базова сума замовлення (float)
    discount: знижка у відсотках (float)
    delivery_cost: вартість доставки (float)

    Повертає підсумкову суму замовлення.

    >>> calculate_order_total(1000, 10, 50)
    950.0
    >>> calculate_order_total(500, 0, 100)
    600.0
    >>> calculate_order_total(200, 25, 40)
    190.0
    """
    if order_total < 0 or discount < 0 or delivery_cost < 0:
        raise ValueError("Значення не можуть бути від'ємними")

    if discount > 100:
        raise ValueError("Знижка не може бути більшою за 100%")

    final_amount = order_total - (order_total * discount / 100) + delivery_cost
    return float(final_amount)


if __name__ == "__main__":
    total = float(input("Введіть базову суму замовлення: "))
    discount = float(input("Введіть знижку (%): "))
    delivery = float(input("Введіть вартість доставки: "))

    result = calculate_order_total(total, discount, delivery)
    print(f"Підсумкова сума замовлення: {result}")