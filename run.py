from sourse import calc_phi
from sourse import calc_e
from sourse import evclid
from sourse import crypting_nums
from sourse import encrypting_nums


raw = input("Введите открытое сообщение: ")
lit1, lit2, lit3 = raw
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

result = ''.join(
    ch.upper() if r.isupper() else ch
    for ch, r in zip(encrypted_lits, raw)
)

print(f"Расшифрованное сообщение: {result}")