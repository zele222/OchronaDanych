Aleksander Żelechowski 337804
https://github.com/zele222/OchronaDanych

# Zad 1

Polecenia OpenSSL: README.md
Wynik weryfikacji: verify -CAfile ca.crt -purpose sslserver serwer.crt -> serwer.crt: OK
Issuer: CN=Lab9 CA zele222
Subject: CN=localhost
SAN: DNS:localhost
EKU: TLS Web Server Authentication (serverAuth)

Certyfikat serwera jest certyfikatem końcowym. Z CA:TRUE właściciel jego klucza prywatnego mógłby wystawiać certyfikaty dla dowolnych nazw, którym ufaliby wszyscy klienci naszego CA

# Zad 2

Próby curl:
1. --cacert /pki/ca.crt https://localhost:8443/ -> HTTP 200, kod curl 0
2. https://localhost:8443/ (bez CA) -> 000, "unable to get local issuer certificate (20)", kod curl 60
3. --cacert /pki/ca.crt https://127.0.0.1:8443/ -> 000, "no alternative certificate subject name matches target IPv4 address '127.0.0.1'", kod curl 60
Wersja TLS: TLSv1.3 (s_client: Verification: OK, Verified peername: localhost)
Wpis logu: ::1 [05/Dec/2026:19:53:56 +0000] "GET / HTTP/1.1" 200 TLSv1.3 klient="-" weryfikacja=NONE

Klient sprawdza czy łańcuch prowadzi do CA z jego magazynu zaufania, czy certyfikat jest ważny i ma przeznaczenie serverAuth i czy nazwa z URL zgadza się z SAN

# Zad 3

Próby curl (--cacert /pki/ca.crt https://localhost:9443/):
1. bez certyfikatu klienta -> odrzucone, 000, "tlsv13 alert certificate required", kod curl 56
2. klient.crt + klient.key (CN=student-zele222) -> HTTP 200, kod curl 0
3. klient-obcy.crt (obce CA) -> odrzucone, 000, "tlsv1 alert unknown ca", kod curl 56
Wpisy z logu:
- bez certyfikatu: SSL Library Error: error:0A0000C7:SSL routines::peer did not return a certificate
- poprawny certyfikat: "GET / HTTP/1.1" 200 TLSv1.3 klient="student-zele222" weryfikacja=SUCCESS
- obce CA: AH02276: Certificate Verification: Error (20): unable to get local issuer certificate [subject: CN=klient-obcy / issuer: CN=Obce CA (fikcyjne)]

Poprawny certyfikat potwierdza tylko, że klient ma klucz prywatny do certyfikatu wystawionego przez zaufane CA, a prawo dostępu do konkretnego zasobu nadaje osobna reguła autoryzacji. Bez niej dostęp dostaje każdy certyfikat z naszego CA