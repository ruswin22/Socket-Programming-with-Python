import socket
import time

HEADERSIZE = 10

server_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_sock.bind(('localhost', 1234))
server_sock.listen(4)

while True:
    clientsock, addr = server_sock.accept()
    print(f"Connection from {addr} has been established")

    msg = "Welcome to the server"
    # header length 10
    msg = f'{len(msg):<{HEADERSIZE}}' + msg

    clientsock.send(msg.encode("utf-8"))

    while True:
        time.sleep(3)
        msg = f"The time is {time.time()}"
        msg = f'{len(msg):<{HEADERSIZE}}' + msg
        clientsock.send(msg.encode("utf-8"))
