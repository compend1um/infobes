import math

def euler_totient(n):
    res = []
    for i in range(1, n):
        if math.gcd(i, n) == 1:
            res.append(i)
    return res

def calc_phi(p, q):
    return (p - 1) * (q - 1)

def calc_e(fi):
    e = 3
    while math.gcd(e, fi) != 1:
        e += 2
    return e


def evclid(fi, e):
    a, b = fi, e

    x1, x2, y1, y2 = 0, 1, 1, 0

    while b > 0:
        q = a // b
        r = a - q * b
        x = x2 - q * x1
        y = y2 - q * y1

        a = b
        b = r
        x2 = x1
        x1 = x

        y2 = y1
        y1 = y

    return y2 % fi


alphabet = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
ru_dict = {letter: i for i, letter in enumerate(alphabet, start=1)}
rev_dict = {v: k for k, v in ru_dict.items()}


def crypting_nums(*lit):
    nums = []
    for i in lit:
        nums.append(ru_dict[i.lower()])
    return nums


def encrypting_nums(nums):
    lits = []
    for i in nums:
        lits.append(rev_dict[i].upper())
    return lits