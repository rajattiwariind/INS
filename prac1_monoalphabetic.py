def do_encrypt(p, s, ch):
    c = [''] * len(s)

    for i in range(len(s)):
        char = s[i]
        if char.lower() in p:
            index = p.index(char.lower())
            if char.isupper():
                c[i] = ch[index].upper()
            else:
                c[i] = ch[index].lower()
        else:
            c[i] = char
    return "".join(c)


def do_decrypt(p, s, ch):
    p1 = [''] * len(s)

    for i in range(len(s)):
        char = s[i]
        # Convert ch list to lowercase for comparison
        if char.lower() in [x.lower() for x in ch]:
            index = [x.lower() for x in ch].index(char.lower())
            if char.isupper():
                p1[i] = p[index].upper()
            else:
                p1[i] = p[index].lower()
        else:
            p1[i] = char
    return "".join(p1)


def main():
    p = ["a","b","c","d","e","f","g","h","i","j","k","l","m",
         "n","o","p","q","r","s","t","u","v","w","x","y","z"]

    ch = ["C","A","B","D","E","G","F","J","I","H","M","K","L",
          "N","P","O","S","R","Q","V","U","T","Z","Y","X","W"]

    s = input("Enter the text to be encrypted: ")

    en = do_encrypt(p, s, ch)
    dn = do_decrypt(p, en, ch)
    print("Encrypted:", en)
    print("Decrypted:", dn)


if __name__ == "__main__":
    main()
