import hashlib

msg=input("enter the message")

result=hashlib.sha1(msg.encode())
print("the hexadecimal equilane of sha1 is")

print(result.hexdigest())