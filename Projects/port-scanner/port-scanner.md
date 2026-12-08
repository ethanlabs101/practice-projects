## Port Scanner - Python

***PScan - a menu-driven TCP port scanner built in Python while learning network fundamentals.***

Lately, I have been experimenting with web-application pentesting, and network pentesting.
I've been working with tools like ping, nmap, metasploit, sqlmap, burpsuite as well as
studying portswigger sql injection coursework and labs. 

In the past I have built things that were interesting to me or fun or looked cool and those
things are amazing and will continue, but they are essentially building blocks for 
where I want to be in the coming future. 

Now my goal is to grind fundamentals in a few specific languages such as, C, Python, Bash,
and learn multiple cyber security concepts to become more efficient and experienced as a
researcher and engineer.

---

### Notice:

> ***For use only against systems you own or are explicitly authorized to test.***

---

### Now lets get to the code.

My Python fundamentals are a little rusty but the language is very readable. I have 
recently been doing freecodecamp exercises and am about halfway through but it feels like 
I was entering tutorial hell and decided to use what I know plus a few documentation
references to make a working tool/concept.

---

### Click the version below to explore each version + documentation

<details>
<summary><b><code>v1.0.0</code></b></summary>

```python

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

```
***See V1.0.0 [Source](https://github.com/ethanlabs101/practice-projects/blob/main/Projects/port-scanner/pscan-v1.0.0.py)***

### What v1.0.0 does

- Takes a target host from the user
- Pings it first to check it's alive
- If the host doesn't answer ping, gives a manual "scan anyway?" override with a retry loop - Similar to -Pn in nmap
- Takes a port range, validates it, clamps it to a legal max
- Scans TCP ports and reports which are OPEN
- Counts open vs closed and prints a summary
- Never crashes on bad input - handles non-numbers, empty input, out-of-range, and unresolvable domains gracefully

---

### Python concepts learned/used

- socket module - TCP sockets, connect_ex, settimeout, close
- Functions with parameters - scanTarget(host, ports), ping(host)
- for loops + range() - range(1, ports +1)
- while loops - the retry loop
- if/elif/else and why elif/else branches can be unreachable (scope)
- try/except - catching ValueError and socket.gaierror, specifically (not bare except)
- subprocess.run() - running shell commands, reading returncode, capturing output
- Type conversion - int(), and that input() always returns a string
- Truthiness vs equality - the host == True and 1 == True gotchas
- Boolean logic - and / or, chained comparisons
- Scope - local vs global, UnboundLocalError
- sys.exit(), string methods (.lower()), f-strings, None vs null

---

### Security concepts

- Host liveness checks (ping) and that ICMP gets blocked - exactly why nmap -Pn exists
- Port scanning = network recon, the scanning/enumeration phase of the attack chain
- TCP connect = port open
- Avoiding command injection - passing subprocess a list, not shell=True with a string
- Defensive programming - never trusting the user input with input validation

</details>

<details>
<summary><b><code>v2.0.0</code></b></summary>

```python
## -- Version 2.0.0
# Need to lock down UDP should become like nmap -sU

import socket, sys, subprocess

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

```
***See V2.0.0 [Source](https://github.com/ethanlabs101/practice-projects/blob/main/Projects/port-scanner/pscan-v2.0.0.py)***

### What's new in v2.0.0
- A menu-driven CLI with a while True main loop and a figlet banner
- Modularized into small functions - mainMenu, optionOne/Two, infoPrompt, etc
- A cflag boolean threaded through the call chain to route TCP vs UDP from one code path
- A replay loop (continueMessage) so you can scan again without restarting
- Menu input validation (try/except on the choice) and dispatch via if/elif
- UDP mode coming soon

---

## Concepts learned/used

- Program architecture - splitting one script into coordinated functions
- Control flow across a call chain
- while True as an app's main loop
- Socket types - SOCK_STREAM (TCP) vs SOCK_DGRAM (UDP)
- Raw strings(r"""...""") for the banner
- Passing flags/parameters to parameterize behavior

---

## v3.0.0 Ideas

- Raw sockets handling - UDP scanning capabilities
- multi-threads - more scanning speed and efficiency

</details>

<details>
<summary><b><code>v3.0.0</code></b></summary>
    ## Coming Soon
    PScan turned into an actual small project so it now has its own [repo](https://github.com/ethanlabs101/PScan)
</details>
