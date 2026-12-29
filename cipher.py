def encrypt(plain, chars, key):
    encmsg = ""
    for char in plain:
        if char in chars:
            index = chars.index(char)
            encmsg += key[index]
        else:
            encmsg += char
    return encmsg


def decrypt(enc, chars, key):
    decmsg = ""
    for char in enc:
        if char in key:
            index = key.index(char)
            decmsg += chars[index]
        else:
            decmsg += char
    return decmsg

    
