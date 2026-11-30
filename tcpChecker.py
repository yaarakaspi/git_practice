from scapy import *
import ipaddress #for checking if ip is valid
IP = "Enter ip laterrrr"

def valid_ip(ip):
    """
    Checks if valid ip using external library ipaddress
    and extra connect()
    :param ip: the ip to check(string)
    :return: True if valid, False otherwise
    """
    # checking if valid numbers(0-255)
    try:
        ipaddress.ip_address(ip)
        return True
    except ValueError:
        return False

    # checking if ip exists
    #TODO add this part


def valid_port():
    pass
    #TODO add this function(try 3 way handshake)


def main():
    ip = input("Enter ip to check with")
    while not valid_ip(ip):
        print("Entered IP is not valid...")
        ip = input("Enter ip to check with")

    print("Valid ports: ", end="") # for no newline

    for port in range(20, 1025):
        if valid_port():
            print(f"{port}, ", end="")

if __name__ == "__main__":
    main()