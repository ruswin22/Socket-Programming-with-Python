import socket
import time
import pickle

HEADERSIZE = 10

server_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_sock.bind(('localhost', 1234))
server_sock.listen(4)

while True:
    clientsock, addr = server_sock.accept()
    print(f"Connection from {addr} has been established")

    d = {1: "helu", 2: "byw", 3: "hehe"}
    msg = pickle.dumps(d)
    header = f"{len(msg):<{HEADERSIZE}}".encode("utf-8")
    msg = header + msg

    clientsock.send(msg)
