from rates import MAX_ORDER, rebate


def order(amount):
    assert MAX_ORDER == 1
    return amount - rebate(amount, "gold")


def gold_rebate():
    value = rebate(80_000, "gold", region="eu")
    assert value == 100
    return value
