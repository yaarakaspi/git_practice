from scapy.all import *

SERVER_IP = "127.0.0.1"
SERVER_PORT = 12345


def send_msg(msg):
    """
    sends secret msg to server
    :param msg: the message to send
    :return: none
    """
    msg = msg + '\n'
    for c in msg:
        pkt = IP(dst=SERVER_IP) / UDP(sport=ord(c), dport=SERVER_PORT)
        send(pkt, verbose=False)


def main():
    while True:
        msg = input("Enter your message(or q to quit): ")
        if msg == "q":
            break
        send_msg(msg)


if __name__ == "__main__":
    main()
