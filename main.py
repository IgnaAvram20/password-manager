import os
from crypto import derive_key, encrypt_data, decrypt_data
from storage import load_vault, save_vault

SALT_FILE = "salt.bin"


def get_salt():
    if os.path.exists(SALT_FILE):
        with open(SALT_FILE, "rb") as f:
            return f.read()
    return None


def save_salt(salt):
    with open(SALT_FILE, "wb") as f:
        f.write(salt)


def main():
    salt = get_salt()
    if not salt:
        print("--- Prima rulare: Setup Parola Principala ---")
        master_pass = input("Setează o parolă principală (nu o uita!): ")
        master_key, new_salt = derive_key(master_pass)
        save_salt(new_salt)
        print("Parola setată cu succes!")
    else:
        master_pass = input("Introdu parola principală: ")
        master_key, _ = derive_key(master_pass, salt)

    vault = load_vault()

    while True:
        print("\n--- MENIU ---")
        print("1. Adaugă o parolă nouă")
        print("2. Vezi parolele salvate")
        print("3. Ieși")
        choice = input("Alege o opțiune (1/2/3): ")

        if choice == "1":
            site = input("Site/Serviciu: ")
            user = input("Username: ")
            pwd = input("Parolă: ")

            try:
                enc_pwd = encrypt_data(pwd, master_key).decode('utf-8')
                vault[site] = {"user": user, "password": enc_pwd}
                save_vault(vault)
                print("✅ Salvat cu succes!")
            except Exception as e:
                print("❌ Eroare la criptare:", e)

        elif choice == "2":
            if not vault:
                print("Nu ai nicio parolă salvată.")
                continue

            print("\n--- Parolele Tale ---")
            for site, data in vault.items():
                try:
                    dec_pwd = decrypt_data(data["password"].encode('utf-8'), master_key)
                    print(f"Site: {site} | User: {data['user']} | Parolă: {dec_pwd}")
                except Exception:
                    print("❌ Eroare: Parola principală este greșită!")
                    return

        elif choice == "3":
            print("La revedere!")
            break
        else:
            print("Opțiune invalidă. Alege 1, 2 sau 3.")


if __name__ == "__main__":
    main()