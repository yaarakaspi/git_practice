import socket

my_soc = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

while True:
    data2send = input("Enter message to send(or exit to quit): ")
    try:
        my_soc.sendto(data2send.encode(), ('192.168.4.76', 8821))
    except Exception as e:
        break

    if data2send.lower() == "exit":
        break

    data, remove_address = my_soc.recvfrom(1024)
    print(f"The Server sent: {data.decode()}")

my_soc.close()