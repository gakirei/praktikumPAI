# k1 = KEY1
# k21 = KEY2 ^ KEY1
# k23 = KEY2 ^ KEY3
# k1234 = KEY4 ^ KEY1 ^ KEY3 ^ KEY2
# f45 = FLAG ^ KEY4 ^ KEY5


# Input dari soal (hex)
k1   = bytes.fromhex("3c3f0193af37d2ebbc50cc6b91d27cf61197")
k21  = bytes.fromhex("ff76edcad455b6881b92f726987cbf30c68c")
k23  = bytes.fromhex("611568312c102d4d921f26199d39fe973118")
k1234= bytes.fromhex("91ec5a6fa8a12f908f161850c591459c3887")
f45  = bytes.fromhex("0269dd12fe3435ea63f63aef17f8362cdba8")

# Fungsi XOR untuk dua byte strings
bxor = lambda a,b: bytes(x ^ y for x,y in zip(a,b))

# Melakukan operasi XOR untuk mendapatkan KEY1, KEY2, KEY3, KEY4
KEY1 = k1
KEY2 = bxor(k21, KEY1)  # KEY2 = k21 ^ KEY1
KEY3 = bxor(KEY2, k23)  # KEY3 = KEY2 ^ k23
KEY4 = bxor(bxor(bxor(k1234, KEY1), KEY3), KEY2)    # KEY4 = k1234 ^ KEY1 ^ KEY3 ^ KEY2

# Dari persamaan:
# f45 = FLAG ^ KEY4 ^ KEY5

# Maka:
# FLAG ^ KEY5 = f45 ^ KEY4

# Hitung FLAG ^ KEY5
X = bxor(f45, KEY4)

# Dari analisis byte pertama sampai keempat dari X dan KEYS
KEY5 = bytes(a ^ b for a, b in zip(X[:4], b'cry{'))

# Fungsi ini memperpanjang key dengan cara mengulanginya beberapa kali agar panjangnya sesuai dengan data yang akan diproses dalam operasi XOR
def repeat_key(key, length):
    return (key * (length // len(key) + 1))[:length]

# Hitung FLAG
FLAG = bxor(X, repeat_key(KEY5, len(X)))
print(FLAG.decode())

