import socket

client_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# connect to <ip> and <port>
client_sock.connect(('localhost', 1234))

full_msg = ''
while True:
# 1024 - buffer (chunks of data to receive at a time)
    msg = client_sock.recv(8)
    if len(msg) <= 0:
        break
    full_msg += msg.decode("utf-8")
print(full_msg)