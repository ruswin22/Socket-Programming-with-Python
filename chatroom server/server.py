import socket
# os level io, for os compatibility
import select


HEADER_LENGTH = 10
IP = "127.0.0.1"
PORT = 1234


server_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# Allow this socket to reuse the port immediately after restart
server_sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

server_sock.bind((IP, PORT))
server_sock.listen()

sockets_list = [server_sock]

clients = {}


def receive_msg(client_sock):
    try:
        message_header = client_sock.recv(HEADER_LENGTH)

        if not len(message_header):
            return False
        
        message_length = int(message_header.decode("utf-8").strip())
        
        return {"header": message_header, "data": client_sock.recv(message_length)}
    except:
        return False
    
while True:
    read_socks, _, excetion_socks = select.select(sockets_list, [], sockets_list)

    for notified_sock in read_socks:
        if notified_sock == server_sock:
            client_sock, client_addr = server_sock.accept()

            user = receive_msg(client_sock)
            if user is False:
                continue
            sockets_list.append(client_sock)
            clients[client_sock] = user

            print(f"Accepted new connection from {client_addr[0]}: {client_addr[1]} username: {user['data'].decode('utf-8')}")

        else:
            message = receive_msg(notified_sock)

            if message is False:
                print(f"Closed connection from {clients[notified_sock]['data'].decode('utf-8')}")
                sockets_list.remove(notified_sock)
                del clients[notified_sock]
                continue

            user = clients[notified_sock]
            print(f"Received message from {user['data'].decode('utf-8')}: {message['data'].decode('utf-8')}")

            for client_sock in clients:
                if client_sock != notified_sock:
                    client_sock.send(user['header'] + user['data'] + message['header'] + message['data'])
    
    for notified_sock in excetion_socks:
        sockets_list.remove(notified_sock)
        del clients[notified_sock]