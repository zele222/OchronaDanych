Aleksander Żelechowski 337804
https://github.com/zele222/OchronaDanych


# Zad 1
```text
Adres URL               Kod HTTP przed zmiana   Kod HTTP po zmianie
/materialy/             200 OK                  403 Forbidden
/materialy/notatka.txt  200 OK	                200 OK
/wewnetrzne/	        200 OK	                403 Forbidden
/wewnetrzne/plan.txt	200 OK	                403 Forbidden
```
```text
web-1  | [Wed Nov 04 11:40:26.437135 2026] [authz_core:error] [pid 37:tid 71] [client 172.20.0.1:57286] AH01630: client denied by server configuration: /usr/local/apache2/htdocs/wewnetrzne/plan.txt
```
Wyłączenie listowania ukrywa automatyczny spis plików w katalogu, ale pozwala na pobranie pliku z bezposredniego adresu, a całkowita blokada dostępu odrzuca wszystkie żądania do katalogu i jego plików.

# Zad 2
Próba dostępu do /panel/raport.txt

bez danych logowania: 401

z błędnym hasłem: 401

z poprawnym hasłem: 200

do publicznej strony: 200

Naglowek WWW-Authenticate: Basic realm="Laboratorium 5"

HTTP Basic przesyła login i hasło w tekście, dlatego bez stosowania HTTPS każdy kto podsłuchuje ruch sieciowy może je odczytać


# Zad 3
UID 2 GID 2

Właściciele i prawa plików
```text
olek@AZLap:/mnt/c/users/User/desktop/lab5/pliki-dla-studentow/pliki-dla-studentow$ sudo docker compose exec web ls -ln /lab-data/
total 8
-rw-r-----    1 0        2               48 Nov  4 10:45 ogolny.txt
-rw-------    1 0        2               61 Nov  4 10:45 poufny.txt
```
Skrypt odczytał ogolny.txt, ale zwrócił błąd odczytu dla poufny.txt przed i po włączeniu Basic.

Kody HTTP:

Przed włączeniem HTTP Basic: 200 OK

Po włączeniu Basic: 401 Unauthorized

Po włączeniu Basic z poprawnym hasłem: 200 OK

Zalogowanie do serwera WWW za pomocą mechanizmu Basic nie daje skryptowi CGI praw administratora, ponieważ uwierzytelnienie odbywa się wyłącznie na poziomie protokołu HTTP w serwerze Apache i nie zmienia uprawnień systemowych UID/GID linuksowego procesu wykonującego kod.