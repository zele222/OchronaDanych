import hashlib
import os
import statistics
import time
from concurrent.futures import ProcessPoolExecutor

from cryptography.hazmat.primitives import padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

KLUCZ = bytes.fromhex("603deb1015ca71be2b73aef0857d77811f352c073b6108d72d9810a30914dff4")
IV_CBC = bytes.fromhex("000102030405060708090a0b0c0d0e0f")
NONCE_CTR = bytes.fromhex("f0f1f2f3f4f5f6f7")

PORCJA = 65536


def ecb_worker(fragment):
    enc = Cipher(algorithms.AES(KLUCZ), modes.ECB()).encryptor()
    return enc.update(fragment) + enc.finalize()


def cbc_worker(zadanie):
    fragment, iv = zadanie
    dec = Cipher(algorithms.AES(KLUCZ), modes.CBC(iv)).decryptor()
    return dec.update(fragment) + dec.finalize()


def ctr_worker(zadanie):
    fragment, nr_bloku = zadanie
    licznik = NONCE_CTR + nr_bloku.to_bytes(8, "big")
    enc = Cipher(algorithms.AES(KLUCZ), modes.CTR(licznik)).encryptor()
    return enc.update(fragment) + enc.finalize()


def policz_bloki(dane):
    bloki = set()
    for i in range(0, len(dane), 16):
        bloki.add(dane[i:i + 16])
    return len(bloki)


def zad1():
    with open("dane.bin", "rb") as f:
        dane = f.read()

    porcje = [dane[i:i + PORCJA] for i in range(0, len(dane), PORCJA)]
    with ProcessPoolExecutor(max_workers=4) as pool:
        szyfr_par = b"".join(pool.map(ecb_worker, porcje))

    szyfr_seq = ecb_worker(dane)

    print("Zadanie 1 (ECB)")
    print("zgodnosc:", szyfr_par == szyfr_seq)
    print("sha256:", hashlib.sha256(szyfr_par).hexdigest()[:16])
    print("rozne bloki:", policz_bloki(szyfr_par), "/", len(szyfr_par) // 16)
    print()


def zad2():
    with open("cbc.bin", "rb") as f:
        szyfr = f.read()

    zadania = []
    for offset in range(0, len(szyfr), PORCJA):
        frag = szyfr[offset:offset + PORCJA]
        iv = IV_CBC if offset == 0 else szyfr[offset - 16:offset]
        zadania.append((frag, iv))

    with ProcessPoolExecutor(max_workers=4) as pool:
        odszyfr_pad = b"".join(pool.map(cbc_worker, zadania))

    unpadder = padding.PKCS7(128).unpadder()
    tekst_par = unpadder.update(odszyfr_pad) + unpadder.finalize()

    # wersja sekwencyjna do porownania
    dec = Cipher(algorithms.AES(KLUCZ), modes.CBC(IV_CBC)).decryptor()
    odszyfr_seq_pad = dec.update(szyfr) + dec.finalize()
    unpadder2 = padding.PKCS7(128).unpadder()
    tekst_seq = unpadder2.update(odszyfr_seq_pad) + unpadder2.finalize()

    wiersze = tekst_par.decode("utf-8").splitlines()

    print("Zadanie 2 (CBC)")
    print("zgodnosc:", tekst_par == tekst_seq)
    print("dlugosc:", len(tekst_par))
    print("sha256:", hashlib.sha256(tekst_par).hexdigest()[:16])
    print("ostatni wiersz:", wiersze[-1])
    print()


def ctr_pula(dane, rozmiar_porcji, pool):
    zadania = []
    for offset in range(0, len(dane), rozmiar_porcji):
        zadania.append((dane[offset:offset + rozmiar_porcji], offset // 16))
    return b"".join(pool.map(ctr_worker, zadania))


def zad3():
    with open("dane.bin", "rb") as f:
        dane = f.read()

    with ProcessPoolExecutor(max_workers=4) as pool:
        szyfr_par = ctr_pula(dane, PORCJA, pool)
    szyfr_seq = ctr_worker((dane, 0))

    print("Zadanie 3 (CTR)")
    print("zgodnosc:", szyfr_par == szyfr_seq)
    print("sha256:", hashlib.sha256(szyfr_par).hexdigest()[:16])
    print("rozne bloki:", policz_bloki(szyfr_par), "/", len(szyfr_par) // 16)
    print()

    # pomiar 8 MiB
    rozmiar = 8 * 1024 * 1024
    porcja_pomiar = 1024 * 1024  # 1 MiB
    losowe = os.urandom(rozmiar)
    rozmiar_mib = rozmiar / 1048576

    # rozgrzewka i wynik referencyjny
    ref = ctr_worker((losowe, 0))

    czasy_seq = []
    for _ in range(3):
        t0 = time.perf_counter()
        wynik = ctr_worker((losowe, 0))
        t1 = time.perf_counter()
        assert wynik == ref
        czasy_seq.append(t1 - t0)

    med_seq = statistics.median(czasy_seq)
    print(f"CPU: {os.cpu_count()}, porcja: {porcja_pomiar // 1024} KiB")
    print(f"seq    | przetw: {med_seq:.6f} s ({rozmiar_mib / med_seq:.2f} MiB/s)")

    for n in (1, 4):
        czasy_przetw = []
        czasy_calosc = []
        for _ in range(3):
            t_start = time.perf_counter()
            with ProcessPoolExecutor(max_workers=n) as pool:
                # rozgrzewka pracownikow
                list(pool.map(ctr_worker, [(b"\x00" * 16, 0)] * n))

                t0 = time.perf_counter()
                wynik = ctr_pula(losowe, porcja_pomiar, pool)
                t1 = time.perf_counter()
            t_koniec = time.perf_counter()

            assert wynik == ref
            czasy_przetw.append(t1 - t0)
            czasy_calosc.append(t_koniec - t_start)

        m_przetw = statistics.median(czasy_przetw)
        m_calosc = statistics.median(czasy_calosc)
        print(
            f"pula {n} | przetw: {m_przetw:.6f} s ({rozmiar_mib / m_przetw:.2f} MiB/s) | "
            f"calosc: {m_calosc:.6f} s ({rozmiar_mib / m_calosc:.2f} MiB/s)"
        )


if __name__ == "__main__":
    zad1()
    zad2()
    zad3()