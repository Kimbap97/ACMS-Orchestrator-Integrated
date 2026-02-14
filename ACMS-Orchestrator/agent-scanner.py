# agent/scanner.py
import socket

def check_open_ports(ip):
    target_ports = [21, 22, 80, 443, 3306]
    for port in target_ports:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)
        if s.connect_ex((ip, port)) == 0:
            print(f"[!] Puerto {port} abierto en {ip}")
        s.close()

if __name__ == "__main__":
    check_open_ports("127.0.0.1")