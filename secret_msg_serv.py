from scapy.all import *
from scapy.layers.inet import UDP

MY_IP = "192.168.20.1"  # change to wanted IP
SERVER_PORT = 12345


def my_fil(p):
    """
    filtering packets based on the ip and if udp
    :param p: the packe to filter
    :return: True if fits, False otherwise
    """
    return IP in p and UDP in p and p[UDP].dport == SERVER_PORT


def print_secret(p):
    """
    Translates src port from ascii value to letter
    :param p: the packet to get src port from
    :return: none
    """
    msg = p[UDP].sport
    msg = chr(msg)
    print(msg, end="", flush=True)


def main():
    sniff(iface=conf.loopback_name, lfilter=my_fil, prn=print_secret)


if __name__ == "__main__":
    main()
