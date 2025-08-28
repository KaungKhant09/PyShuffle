# encryption/decryption program

import random, string

chars = list(string.punctuation + string.digits + string.ascii_letters + " ")

def main():
    while True:
        action = input("\n'E' to encrypt or 'D' to decrypt: ").upper()
        if action in "ED":
            break
        print("Invalid input. Try again!")

    while True:
        try:
            seed = int(input("\nEnter seed: "))
            break
        except ValueError:
            print("Invalid seed. Try again!")

    keys = chars.copy()
    random.seed(seed)
    random.shuffle(keys)

    if action == "E":
        encrypt(keys)
    else:
        decrypt(keys)

def encrypt(keys):
    plain_text = input("\nEnter a message to encrypt: ")
    cipher_text = ""
    for letter in plain_text: # for every letter in plain_text,
        index = chars.index(letter) # goes to chars and find out the corresponding index number
        cipher_text += keys[index] # using that index number find the corresponding letter in keys
    print(f"Encrypted message: {cipher_text}")

def decrypt(keys):
    cipher_text = input("\nEnter a message to decrypt: ")
    plain_text = ""
    for letter in cipher_text:  # for every letter in cipher_text,
        index = keys.index(letter)  # goes to keys and find out the corresponding index number
        plain_text += chars[index]  # using that index number find the corresponding letter in chars
    print(f"Decrypted message: {plain_text}")

main()