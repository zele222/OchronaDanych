#!/usr/bin/python3
import os

print("Content-Type: text/plain; charset=utf-8\n")
print(f"UID: {os.geteuid()} GID: {os.getegid()}")

for p in ["/lab-data/ogolny.txt", "/lab-data/poufny.txt"]:
    try:
        with open(p, "r") as f:
            print(f"{p}: {f.read().strip()}")
    except Exception:
        print(f"{p}: Blad odczytu")