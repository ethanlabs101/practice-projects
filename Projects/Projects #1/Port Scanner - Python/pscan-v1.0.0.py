## -- Version 1.0.0

import socket, sys, subprocess

def scanTarget(host, ports):

    closed = 0
    opened = 0

    for port in range(1, ports + 1):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)
        try: 
            result = s.connect_ex((host, port))
        except socket.gaierror:
            print(f"Host: {host} is not a valid domain name.")
            sys.exit()
            
        s.close()

        if result == 0:
            print(f"port {port} is OPEN")
            opened += 1
        else:
            closed += 1

    print(f"Total closed ports: {closed}")
    print(f"Total open ports: {opened}")

def ping(host):

    cmd = ['ping', '-c', '4', host]
    r = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    print(f"{host}")
    if r.returncode == 0:
        print(f"Host: {host} is a valid address.")
    if r.returncode != 0:
        while True:
            print(f"Host {host} didn't respond to ping\n(Might just block ICMP or incorrect address/network error.)")
            response = input("Scan anyway? (y/n)").lower()
            if response == "y":
                return
            elif response == "n":
                print(f"Aborting scan for {host}")
                sys.exit()
            else:
                print("Invalid input - Please enter y or n.")

host = input("target host: ")
ping(host)

try:
    ports = int(input("Max Range 1 to 65535\nEnter target port range(1 to x): "))
except ValueError:
    print("Not a valid number — defaulting to 1000.")
    ports = 1000

if ports > 65535:
    print("Greater than 65535 unsupported. Defaulting to 65535")
    ports = 65535 

if host and ports > 0:
    scanTarget(host, ports)

else:
    print("Error")
    sys.exit()
