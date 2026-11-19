from scapy.all import *

MY_IP = "1.2.3.4" # change to wanted IP


def my_fil(p):
    """
    filtering packets based on the ip and if udp
    :param p: the packe to filter
    :return: True if fits, False otherwise
    """
    return IP in p and p[IP].src == MY_IP and p[IP].dst == MY_IP and UDP in p

def print_secret(p):
    """
    Translates src port from ascii value to letter
    :param p: the packet to get src port from
    :return: none
    """
    msg = p[UDP].sport
    msg = chr(msg)
    print(msg, end="")

def main():
    p = sniff(lfilter= my_fil, prn= print_secret)


if __name__ == "__main__":
    main()
