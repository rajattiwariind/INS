import socket
import ssl

server_socket=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
server_socket.bind(('0.0.0.0',4423))
server_socket.listen(5)
certfile='localhost.crt'
keyfile="localhost.key"

context=ssl.create_default_context(ssl.Purpose.CLIENT_AUTH)
context.load_cert_chain(certfile=certfile,keyfile=keyfile)
print("server is listening on port 4433")
while True:
    client_socket,client_address=server_socket.accept()
    ssl_client_socket=context.wrap_socket(client_socket,server_side=True)
    try:
        data=ssl_client_socket.recv(1024)
        if data:
            print("recived ",data.decode())
            ssl_client_socket.send(b"hello client")
    except ssl.SSLERROR as e:
        print("ssl error",e)
    finally:
        ssl_client_socket.close()
        
