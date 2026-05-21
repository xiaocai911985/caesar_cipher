def encrypt(text, shift):
    result = ""
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            result += chr((ord(ch) - base + shift) % 26 + base)
        else:
            result += ch
    return result

def decrypt(text, shift):
    return encrypt(text, -shift)

if __name__ == "__main__":
    plain = "information security"
    s = 3  # 凯撒偏移量，可自行设定
    encrypted = encrypt(plain, s)
    decrypted = decrypt(encrypted, s)
    print(f"原文: {plain}")
    print(f"加密后: {encrypted}")
    print(f"解密后: {decrypted}")
