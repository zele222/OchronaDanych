from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa, padding

pss = padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=32)

def sprawdz(klucz, dane, podpis):
    try:
        klucz.verify(podpis, dane, pss, hashes.SHA256())
        return "OK"
    except Exception:
        return "BLAD"

pub = serialization.load_pem_public_key(open("klucz_podpisu.pem", "rb").read())
for nazwa in ["faktura.txt", "protokol.txt", "regulamin.txt", "umowa.txt"]:
    dane = open("dokumenty/" + nazwa, "rb").read()
    podpis = open("dokumenty/" + nazwa + ".sig", "rb").read()
    print(nazwa, sprawdz(pub, dane, podpis))

priv = rsa.generate_private_key(65537, 3072)
moj_pub = priv.public_key()
open("moj_klucz_publiczny.pem", "wb").write(
    moj_pub.public_bytes(serialization.Encoding.PEM, serialization.PublicFormat.SubjectPublicKeyInfo)
)

tresc = b"Laboratorium 8: zele222"
moj_podpis = priv.sign(tresc, pss, hashes.SHA256())
open("podpis.txt", "wb").write(tresc)
open("podpis.txt.sig", "wb").write(moj_podpis)

zmieniona = bytes([tresc[0] ^ 1]) + tresc[1:]
print("Oryginał:", sprawdz(moj_pub, tresc, moj_podpis))
print("Zmieniony:", sprawdz(moj_pub, zmieniona, moj_podpis))