# Password Manager CLI

Un manager de parole simplu, rulat din linia de comandă, care stochează parolele criptate folosind AES (prin librăria cryptography).

## Cum se instaleaza
1. `pip install -r requirements.txt`

## Cum se ruleaza
1. `python main.py` (sau `py main.py`)

## Arhitectura
- `main.py`: Interfața în linie de comandă (meniul).
- `crypto.py`: Logica de criptare/decriptare folosind o parolă principală (Master Password) și un salt generat aleator.
- `storage.py`: Salvare și citire din fișierul local `vault.json`.

## Cum am folosit AI
Am folosit ChatGPT pentru a înțelege cum funcționează librăria `cryptography` (PBKDF2 și Fernet) și pentru a structura logica de citire/scriere a fișierului JSON.

"Proiect finalizat pentru predare."
