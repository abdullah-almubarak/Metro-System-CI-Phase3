from routes.passenger_route import (
    encrypt_passenger_data,
    decrypt_passenger_data
)


# 1: Encryption - Path 1
def test_encrypt_empty():
    assert encrypt_passenger_data("") == ""


# 2: Encryption - Path 2
def test_encrypt_valid():
    encrypted = encrypt_passenger_data("Hi")
    assert encrypted != "Hi"
    assert decrypt_passenger_data(encrypted) == "Hi"


# 3: Decryption - Path 1
def test_decrypt_empty():
    assert decrypt_passenger_data("") == ""


# 4: Decryption - Path 2
def test_decrypt_valid():
    encrypted = encrypt_passenger_data("Hi")
    assert decrypt_passenger_data(encrypted) == "Hi"