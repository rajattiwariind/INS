def encrypt(text,s):
    result=""
    for char in text:
        if char.isupper():
            result+= chr((ord(char)+s-65)%26+65)
        elif char.islower():
            result+=chr((ord (char)+s-97)%26+97)
        else:
            result+=char
    return result

def decrypt(text,s):
    result=""
    for char in text:
        if char.isupper():
            result+= chr((ord(char)-s-65)%26+65)
        elif char.islower():
            result+=chr((ord (char)-s-97)%26+97)
        else:
            result+=char
    return result

if __name__=="__main__":
    text=input("enter the message to be encrypted")
    key=int(input("enter the key"))
    encrypted_text=encrypt(text,key)
    print("encrypted text",encrypted_text)
    decrpted_text=decrypt(encrypted_text,key)
    print("decrypted text",decrpted_text)
