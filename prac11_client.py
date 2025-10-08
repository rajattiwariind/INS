import socket
import ssl

client_socket=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
server_ip="127.0.0.1"
server_port=4423
client_socket.connect((server_ip,server_port))

context=ssl.create_default_context(ssl.Purpose.SERVER_AUTH)
context.check_hostname=False
context.verify_mode=ssl.CERT_NONE
ssl_client_socket=context.wrap_socket(client_socket,server_hostname=server_ip)
try:
        
            ssl_client_socket.send(b"hello server")
            response=ssl_client_socket.recv(1024)
            print("server response:",response.decode())
except ssl.SSLERROR as e:
        print("ssl error",e)
finally:
        ssl_client_socket.close()
        
