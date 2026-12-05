# Zad 1

```
docker compose run --rm narzedzia genpkey -algorithm EC -pkeyopt ec_paramgen_curve:P-256 -aes256 -out ca.key
docker compose run --rm narzedzia req -new -x509 -key ca.key -sha256 -days 30 -subj "/CN=Lab9 CA zele222" -addext "basicConstraints=critical,CA:TRUE" -addext "keyUsage=critical,keyCertSign,cRLSign" -out ca.crt
docker compose run --rm narzedzia genpkey -algorithm EC -pkeyopt ec_paramgen_curve:P-256 -out serwer.key
docker compose run --rm narzedzia req -new -key serwer.key -subj "/CN=localhost" -out serwer.csr
docker compose run --rm narzedzia x509 -req -in serwer.csr -CA ca.crt -CAkey ca.key -CAcreateserial -days 30 -sha256 -extfile serwer.ext -out serwer.crt
docker compose run --rm narzedzia verify -CAfile ca.crt -purpose sslserver serwer.crt
docker compose run --rm narzedzia x509 -in serwer.crt -noout -text
```

# Zad 3

```
docker compose run --rm narzedzia genpkey -algorithm EC -pkeyopt ec_paramgen_curve:P-256 -out klient.key
docker compose run --rm narzedzia req -new -key klient.key -subj "/CN=student-zele222" -out klient.csr
docker compose run --rm narzedzia x509 -req -in klient.csr -CA ca.crt -CAkey ca.key -CAcreateserial -days 30 -sha256 -extfile klient.ext -out klient.crt
docker compose run --rm narzedzia verify -CAfile ca.crt -purpose sslclient klient.crt
docker compose exec web curl -sS -o /dev/null -w "%{http_code}\n" --cacert /pki/ca.crt https://localhost:9443/
docker compose exec web curl -sS -o /dev/null -w "%{http_code}\n" --cacert /pki/ca.crt --cert /pki/klient.crt --key /pki/klient.key https://localhost:9443/
docker compose exec web curl -sS -o /dev/null -w "%{http_code}\n" --cacert /pki/ca.crt --cert /pki/obce/klient-obcy.crt --key /pki/obce/klient-obcy.key https://localhost:9443/
```