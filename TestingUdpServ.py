import socket

server_soc = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_soc.bind(('0.0.0.0', 8821))

while True:
    data, client_address = server_soc.recvfrom(1024)
    print(f"Client sent {data.decode()}")
    if data.decode() == "exit":
        break
    try:
        server_soc.sendto(f"Hello {data.decode()}".encode(), client_address)
    except Exception as e:
        pass

server_soc.close()