# pip install git+https://github.com/sanhacks1/rates-2497@main
from rates import MAX_ORDER, rebate


def order(amount):
    assert MAX_ORDER == 1
    return amount - rebate(amount, "gold")
