import socket, sys, subprocess

### - Version 2.0.0
# Need to learn how to lock down UDP pretty sure its a false-positive currently,
# Should become like nmap -sU


def optionOne():
    cflag = True
    infoPrompt(cflag)
    continueMessage()

def optionTwo():
    cflag = False
    infoPrompt(cflag)
    continueMessage()

def optionThree():
    pass

def goodbyeMessage():
    print("\nThanks for using PScan. Goodbye")
    sys.exit()

def infoPrompt(cflag):
    host = input("\nTarget host ip: ")
    ping(host, cflag)

def continueMessage():
    question = input("Continue? (y/n): ").lower()
    if question == "y":
        return
    elif question == "n":
        goodbyeMessage()

def portsPrompt(host, cflag):
    try:
        ports = int(input("Max Range 1 to 65535\nEnter target port range(1 to x): "))
    except ValueError:
        print("Not a valid number — defaulting to 1000.")
        ports = 1000

    if ports > 65535:
        print("Greater than 65535 unsupported. Defaulting to 65535")
        ports = 65535

    if host and ports > 0:
        if cflag == True:
            tcpScan(host, ports)
        elif cflag == False:
            udpScan(host, ports)
    else:
        print("Error")
        sys.exit()

def udpScan(host, ports):

    print("UDP Scans not currently implemented.")
    return
 
def tcpScan(host, ports):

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
    print(f"TCP Scan Complete - {ports} Ports Scanned.")
    return

def ping(host, cflag):

    cmd = ['ping', '-c', '4', host]
    r = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    print(f"{host}")
    if r.returncode == 0:
        print(f"Host: {host} is a valid address.")
        return portsPrompt(host, cflag)
    if r.returncode != 0:
        while True:
            print(f"Host {host} didn't respond to ping\n(Might just block ICMP or incorrect address/network error.)")
            response = input("Scan anyway? (y/n)").lower()
            if response == "y":
                return portsPrompt(host, cflag)
            elif response == "n":
                print(f"Aborting scan for {host}")
                goodbyeMessage()
            else:
                print("Invalid input - Please enter y or n.")

def mainMenu():

    while True:
        print(r"""
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓ 
┃     _______    ______                                   ┃
┃    /       \  /      \                                  ┃
┃    $$$$$$$  |/$$$$$$  |  _______   ______   _______     ┃
┃    $$ |__$$ |$$ \__$$/  /       | /      \ /       \    ┃
┃    $$    $$/ $$      \ /$$$$$$$/  $$$$$$  |$$$$$$$  |   ┃
┃    $$$$$$$/   $$$$$$  |$$ |       /    $$ |$$ |  $$ |   ┃
┃    $$ |      /  \__$$ |$$ \_____ /$$$$$$$ |$$ |  $$ |   ┃
┃    $$ |      $$    $$/ $$       |$$    $$ |$$ |  $$ |   ┃
┃    $$/        $$$$$$/   $$$$$$$/  $$$$$$$/ $$/   $$/    ┃
┃                                                         ┃
┃             ┏━━━━━━━━━━━━━━━━━━━━━━━━━┓                 ┃
┃             ┃ [1] [TCP Port Scan]     ┃                 ┃
┃             ┃ [2] [UDP Port Scan]     ┃                 ┃
┃             ┃ [3] [Ping IP Recon]     ┃                 ┃
┃             ┃ [0] [Exit]              ┃                 ┃
┃             ┗━━━━━━━━━━━━━━━━━━━━━━━━━┛                 ┃
┃                                                         ┃ 
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛ """)
        try:
            prompt = int(input(">_ root@pscan# "))
        except ValueError:
            print("Invalid Input - Valid integers only")
            continue

        if prompt == 1:
            optionOne()
        elif prompt == 2:
            optionTwo()
        elif prompt == 3:
            optionThree()
        elif prompt == 0:
            goodbyeMessage()
        else:
            print("Invalid Input - Please retry")

mainMenu()
