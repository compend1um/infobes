
from sourse import calc_phi
from sourse import calc_e
from sourse import evclid


# input
num1, num2, num3 = 5, 3, 2
p = 101
q = 103


n = p * q
fi = calc_phi(p, q)
e = calc_e(fi)
d = evclid(fi, e)


# output

crypted = [i ** e % n for i in (num1, num2, num3)]

print(f"Зашифрованное сообщение: {crypted[0]}, {crypted[1]}, {crypted[2]}")

encrypted = [i ** d % n for i in crypted]

print(f"Расшифрованное сообщение: {encrypted[0]}, {encrypted[1]}, {encrypted[2]}")