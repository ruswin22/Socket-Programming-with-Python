import socket
import pickle


HEADERSIZE = 10

client_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_sock.connect(('localhost', 1234))

while True:
    full_msg = b''
    new_msg = True
    while True:
        msg = client_sock.recv(16)
        if new_msg:
            print(f"new messge length: {msg[:HEADERSIZE]}")
            msg_len = int(msg[:HEADERSIZE])
            new_msg = False
        full_msg += msg

        if len(full_msg) - HEADERSIZE == msg_len:
            print("full messge recvd")
            print(full_msg[HEADERSIZE:])

            d = pickle.loads(full_msg[HEADERSIZE:])
            print(d)

            new_msg = True
            full_msg = b''
    print(full_msg)