p=23
q=9
a=14
b=16

print("the value of p is ",p,"\n the value of q",q,"\n the private key for alice is",a,"\n , the private key for bob ",b)

x=int(pow(p,a,q))
y=int(pow(p,b,q))

print("public key for alice is",x,"\n private for bob is",y)

xa=int(pow(y,a,q))
xb=int(pow(x,b,q))


print("shared secret value of alice is",xa ,"\n shared value of bob",xb)