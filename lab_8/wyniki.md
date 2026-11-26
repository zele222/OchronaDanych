Aleksander Żelechowski 
https://github.com/zele222/OchronaDanych

# Zad 1
- **p:** `1048601`
- **q:** `1398107`
- **d:** `1396416556673`
- **Czas faktoryzacji:** `0.133755 s`
- **Odszyfrowany tekst:**
```text
Klucz RSA o długości 41 bitów rozkładasz na czynniki w ułamku sekundy. Bezpieczne RSA ma co najmniej 2048 bitów.
```
### Wnioski
Dzielenie próbne wymaga sprawdzania dzielników aż do pierwiastka z n. Dla klucza 2048-bitowego oznacza to rząd 2^1024 operacji i jest niewykonalne na współczesnych komputerach.


# Zad 2
**Status dokumentow:**
- `faktura.txt`: BŁĄD
- `protokol.txt`: OK
- `regulamin.txt`: BŁĄD
- `umowa.txt`: OK

**Weryfikacja podpisu - podpis.txt:**
- Przed zmianą bajtu: `OK`
- Po zmianie 1 bajtu: `BŁĄD`

### Wnioski
Poprawny podpis nie potwierdza tożsamości autora dokumentu, ponieważ bez zaufanego powiązania klucza publicznego z konkretną osobą, plik mógł zostać podpisany przez atakującego jego kluczem.

# Zad 3
- **L dla paczka.bin:** `256`
- **L dla odpowiedz.bin:** `384`
- **Pierwszy wiersz odszyfrowanego tekstu:**
```text
Gratulacje, paczka odszyfrowana poprawnie.
```
- **Wynik kroku 3:** `ODRZUCONO (InvalidTag)`

### Wnioski
RSA jest wolne i ma mały limit długości wiadomości, dlatego duże dane szyfruje się szybszym algorytmem AES-GCM, a RSA szyfruje się tylko krótki, 32-bajtowy klucz AES.