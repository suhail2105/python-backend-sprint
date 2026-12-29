import random
import string
from cipher import decrypt, encrypt

def main():
    chars = " " + string.ascii_letters + string.punctuation + string.digits
    chars = list(chars)
    key = chars.copy()
    random.shuffle(key)
    while True:
        choice = input("Input 'e' for encryption and 'd' for decryption (q to quit)?: ").strip().lower()
        if choice == 'e':
            plain = input("Enter a message to encrypt: ")#encrypting
            print(f"Encrypted message: {encrypt(plain, chars, key)}")
        elif choice == 'd':
            enc = input("Enter a message to decrypt: ")#decrypting
            print(f"Decrypted message: {decrypt(enc, chars, key)}")
        elif choice == 'q':
            break
        else:
            print("Invalid input")



if __name__ == '__main__':
    main()