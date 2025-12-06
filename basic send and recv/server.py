import socket

# server_sock object that used IPv4 protocol and TCP
server_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# The server runs on the localhost <ip> and port number 1234 <port>
server_sock.bind(('localhost', 1234))

# Server can accept 4 connections, with its queue size as 4
server_sock.listen(4)

while True:
    # recieves the client sock obj and address
    clientsock, addr = server_sock.accept()
    print(f"Connection from {addr} has been established and clientsock contains: {clientsock}")

    # encode the message to send to the client in utf-8 format
    clientsock.send("Welcome to the server".encode("utf-8"))

    clientsock.close()