"""Sejf sekretow i kalkulator - celowo podatna aplikacja do laboratorium 7.

Uruchamiaj wylacznie lokalnie, w kontenerze z pakietu. Dane sa fikcyjne.
"""
import sqlite3
import re
from flask import Flask, render_template, request

app = Flask(__name__)
BAZA = "file:/dane/sekrety.db?mode=ro"


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/sekret")
def sekret():
    klucz = request.args.get("klucz", "")
    zapytanie = "SELECT wlasciciel, sekret FROM sekrety WHERE klucz = ?"
    wiersze, blad = [], None
    try:
        with sqlite3.connect(BAZA, uri=True) as db:
            wiersze = db.execute(zapytanie, (klucz,)).fetchall()
    except sqlite3.Error as exc:
        app.logger.exception("Blad bazy danych: %s", exc)
        blad = "Wystapily blad bazy danych."
    return render_template("sekret.html", klucz=klucz, zapytanie=zapytanie, wiersze=wiersze, blad=blad)

@app.route("/kalkulator")
def kalkulator():
    if "wyrazenie" not in request.args:
        return render_template("kalkulator.html", wyrazenie="", wynik=None)
        
    wyrazenie = request.args.get("wyrazenie", "")
    
    if not wyrazenie or len(wyrazenie) > 100:
        return "Bledne wejcie", 400
    
    wzorzec = r'\s*(-?\d+(?:\.\d+)?)\s*([+\-*/])\s*(-?\d+(?:\.\d+)?)\s*'
    dopasowanie = re.fullmatch(wzorzec, wyrazenie)
    
    if not dopasowanie:
        return "Nieprawidlowy format wyrazenia", 400
        
    l1_str, operator, l2_str = dopasowanie.groups()
    l1, l2 = float(l1_str), float(l2_str)
    
    if operator == '/' and l2 == 0:
        return "Blad: dzielenie przez zero", 400

    dzialania = {
        '+': lambda a, b: a + b,
        '-': lambda a, b: a - b,
        '*': lambda a, b: a * b,
        '/': lambda a, b: a / b
    }
    
    wynik = dzialania[operator](l1, l2)
    return render_template("kalkulator.html", wyrazenie=wyrazenie, wynik=wynik)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
