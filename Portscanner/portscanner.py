import socket

def scan(target, ports):
    for port in range(1, ports):
        scan_port(target, port)
    

def scan_port(ip_addr, port):
    try:
        sock = socket.socket()
        sock.connect((ip_addr,port))
        print(f" OPEN PORT: {port}")
    except:
        pass

targets = input("Enter ip adresses and seperate it by ',':  ") 
ports = int(input("Enter how many port you want ot scan: "))

if "," in targets:
    for ip_addr in targets.split(","):
        scan(ip_addr.strip(" "), ports)
else:
    scan(targets , ports)
