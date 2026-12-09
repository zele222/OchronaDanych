Aleksander Żelechowski 337804
https://github.com/zele222/OchronaDanych

# Zad 1
- Wynik porównania: identyczne (`True`)
- SHA-256 kryptogramu: `393bf238029cfbf8`
- Liczba różnych bloków: `32768 / 65536`

Tryb ECB można zrownoleglić, ponieważ każdy blok jest szyfrowany niezależnie. Liczba różnych bloków (połowa wszystkich) ujawnia silną powtarzalność wzorców w danych wejściowych

# Zad 2
- Wynik porównania: identyczne (`True`)
- Długość `1359846` B
- SHA-256 tekstu: `829b2726e1c41c53`
- Ostatni wiersz: `Wiersz 16384: koniec pliku, słowo kontrolne RUBIN-2048.`

Szyfrowania CBC nie da się zrównoleglić, bo obliczenie konkretnego bloku zależy od poprzedniego bloku kryptogramu, a przy deszyfrowaniu wszystkie bloki kryptogramu są już dostępne z góry, więc każda porcję można odszyfrować niezależnie z użyciem ostatniego bloku poprzedniej porcji kryptogramu jako IV.

# Zad 3
- Wynik porównania z kroku 1: identyczne (`True`)
- SHA-256 kryptogramu z kroku 1: `49a720d2ee1b6680` (liczba różnych bloków 16 B: `65536 / 65536`)
- Czasy dla 8 MiB (mediana z 3 powtórzeń, rozmiar porcji: 1024 KiB, wyniki równoległe takie jak w sekwencyjnym):
  - Sekwencyjnie: przetwarzanie `0.005803 s` (`1378.53 MiB/s`)
  - Pula 1 pracownik: przetwarzanie `0.043312 s` (`184.71 MiB/s`), całość `0.312643 s` (`25.59 MiB/s`)
  - Pula 4 pracowników: przetwarzanie `0.038866 s` (`205.83 MiB/s`), całość `0.426797 s` (`18.74 MiB/s`)
- Liczba rdzeni procesora: 8
- Język i rodzaj puli: Python 3, pula procesów (`concurrent.futures.ProcessPoolExecutor`)

Równoległość opłaca się dopiero wtedy, gdy czas samych obliczeń jest wyraźnie większy niż koszt obsługi puli, a w moim pomiarze dla 8 MiB przyspieszenie ograniczyło uruchamianie procesów, kopiowanie danych między nimi i łączenie wyników przy bardzo szybkim szyfrowaniu AES.