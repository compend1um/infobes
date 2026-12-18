
from sourse import calc_phi
from sourse import calc_e
from sourse import evclid
from sourse import crypting_nums
from sourse import encrypting_nums


lit1, lit2, lit3 = input("Введите открытое сообщение: ")
num1, num2, num3 = crypting_nums(lit1, lit2, lit3)

p = 101
q = 103

n = p * q
fi = calc_phi(p, q)
e = calc_e(fi)
d = evclid(fi, e)

print(f"Открытый ключ: {(e, n)}")
print(f"Закрытый ключ: {(d, n)}")

crypted_nums = [i ** e % n for i in (num1, num2, num3)]

print(f"Зашифрованное сообщение: {crypted_nums[0]}, {crypted_nums[1]}, {crypted_nums[2]}")

encrypted_nums = [i ** d % n for i in crypted_nums]

encrypted_lits = encrypting_nums(encrypted_nums)

print(f"Расшифрованное сообщение: {encrypted_lits[0]}{encrypted_lits[1]}{encrypted_lits[2]}")