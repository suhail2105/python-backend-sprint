import random
import string

def encrypt(plain, chars, key):
    encmsg = ""
    for char in plain:
        if char in chars:
            index = chars.index(char)
            encmsg += key[index]
        else:
            encmsg += char
    print(f"Encrypted message: {encmsg}")


def decrypt(enc, chars, key):
    decmsg = ""
    for char in enc:
        if char in key:
            index = key.index(char)
            decmsg += chars[index]
        else:
            decmsg += char
    print(f"Decrypted message: {decmsg}")

    
def main():
    chars = " " + string.ascii_letters + string.punctuation + string.digits
    chars = list(chars)
    key = chars.copy()
    random.shuffle(key)
    while True:
        choice = input("Input 'e' for encryption and 'd' for decryption (q to quit)?: ").strip().lower()
        if choice == 'e':
            plain = input("Enter a message to encrypt: ")#encrypting
            encrypt(plain,chars,key)
        elif choice == 'd':
            enc = input("Enter a message to decrypt: ")#decrypting
            decrypt(enc, chars, key)
        elif choice == 'q':
            break
        else:
            print("Invalid input")
            


if __name__ == '__main__':
    main()