import math, time

def mod_pow(a, b, n):
    res, a = 1, a % n
    while b > 0:
        if b % 2 == 1:
            res = (res * a) % n
        a = (a * a) % n
        b //= 2
    return res

assert mod_pow(4, 13, 497) == 445
assert mod_pow(7, 0, 13) == 1

lines = open("male_rsa.txt").read().splitlines()
n = int(lines[0].split("=")[1])
e = int(lines[1].split("=")[1])
c_list = [int(x) for x in lines[2].split("=")[1].split(",")]

t0 = time.perf_counter()
p = 2 if n % 2 == 0 else next(d for d in range(3, math.isqrt(n) + 1, 2) if n % d == 0)
q = n // p
czas = time.perf_counter() - t0

phi = (p - 1) * (q - 1)
d = pow(e, -1, phi)
assert (e * d) % phi == 1

bajty = b"".join(mod_pow(c, d, n).to_bytes(4, "big") for c in c_list)
print(f"p = {p}\nq = {q}\nd = {d}\nczas = {czas:.6f} s\n")
print("Tekst:", bajty.decode("utf-8").rstrip(" "))