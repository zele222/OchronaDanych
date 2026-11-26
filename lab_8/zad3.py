import os
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

GITHUB_LOGIN = "zele222"
SLOWO_KONTROLNE = "SZAFIR-58"

oaep = padding.OAEP(
    mgf=padding.MGF1(hashes.SHA256()),
    algorithm=hashes.SHA256(),
    label=None
)

def odszyfruj_paczke(dane, klucz_priv):
    if len(dane) < 2:
        raise ValueError("Plik jest za krotki")
    L = int.from_bytes(dane[:2], "big")
    if L != klucz_priv.key_size // 8:
        raise ValueError("Niepoprawna długosc L")
    if len(dane) < L + 30:  # 2 + L + 12 (nonce) + 16 (tag)
        raise ValueError("Plik jest uciety")

    zaszyfr_klucz = dane[2 : 2 + L]
    nonce = dane[2 + L : 2 + L + 12]
    kryptogram = dane[2 + L + 12 :]

    klucz_aes = klucz_priv.decrypt(zaszyfr_klucz, oaep)
    tekst = AESGCM(klucz_aes).decrypt(nonce, kryptogram, None)
    return L, tekst.decode("utf-8")

priv = serialization.load_pem_private_key(
    open("klucz_prywatny.pem", "rb").read(),
    password=b"Lab8-cwiczenie"
)
paczka = open("paczka.bin", "rb").read()
L_paczka, tekst = odszyfruj_paczke(paczka, priv)

print(f"L (paczka.bin) = {L_paczka}")
print(f"Odszyfrowany tekst: {tekst}")

pub_prow = serialization.load_pem_public_key(open("klucz_prowadzacego.pem", "rb").read())
klucz_aes = os.urandom(32)
nonce = os.urandom(12)

tresc = f"{SLOWO_KONTROLNE}\n{GITHUB_LOGIN}".encode("utf-8")
zaszyfr_klucz = pub_prow.encrypt(klucz_aes, oaep)
kryptogram = AESGCM(klucz_aes).encrypt(nonce, tresc, None)

L_odp = len(zaszyfr_klucz)
open("odpowiedz.bin", "wb").write(L_odp.to_bytes(2, "big") + zaszyfr_klucz + nonce + kryptogram)
print(f"L (odpowiedz.bin) = {L_odp}")

kopia = bytearray(paczka)
kopia[-1] ^= 1
try:
    odszyfruj_paczke(bytes(kopia), priv)
    print("Test zmiany bajtu: BLAD (odszyfrowano)")
except Exception as e:
    print(f"Test zmiany bajtu: ODRZUCONO ({type(e).__name__})")