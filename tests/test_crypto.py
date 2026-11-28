from crypto import derive_key, encrypt_data, decrypt_data


def test_encrypt_decrypt():
    parola_master = "test123"
    key, salt = derive_key(parola_master)

    text_original = "parola_mea_secreta"
    text_criptat = encrypt_data(text_original, key)

    assert text_original != text_criptat.decode()

    text_decriptat = decrypt_data(text_criptat, key)
    assert text_original == text_decriptat