import os
import platform
import subprocess

print("===== SMALL OFFICE NETWORK TROUBLESHOOTING =====")

# Identify Network Hardware Components
print("\n1. NETWORK HARDWARE COMPONENTS")

components = {
    "NIC": "Connects a computer to a network.",
    "Switch": "Connects multiple devices in a LAN.",
    "Router": "Connects different networks and provides internet access.",
    "Cables": "Connect devices using Ethernet connections."
}

for name, description in components.items():
    print(name, ":", description)


# Network Configuration
print("\n2. NETWORK CONFIGURATION")

system = platform.system()

if system == "Windows":
    command = "ipconfig /all"
elif system == "Linux":
    command = "ip addr"
else:
    command = "ifconfig"

print("\nExecuting:", command)
os.system(command)


# Network Diagnostic Commands
print("\n3. NETWORK DIAGNOSTICS")

ip = input("Enter IP address to test (example: 8.8.8.8): ")

print("\nTesting Network Connectivity...")
subprocess.run(["ping", "-n" if system == "Windows" else "-c",
                "4", ip])

print("\nChecking Network Route...")

if system == "Windows":
    os.system("tracert " + ip)
else:
    os.system("traceroute " + ip)


# DNS Testing
print("\n4. DNS TESTING")

if system == "Windows":
    os.system("nslookup google.com")
else:
    os.system("nslookup google.com")


# Final Message
print("\n===== TROUBLESHOOTING COMPLETED =====")