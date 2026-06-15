import socket
import requests
import nmap
from datetime import datetime

def port_scan(target,start_port,end_port):
    print(f"Scanning {target} for open ports from {start_port} to {end_port}...")
    oprn_ports = []
    for port in range(start_port, end_port ):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex((target, port))
        if result == 0:
            oprn_ports.append(port)
        sock.close()
    return oprn_ports




def banner_grabbing(target,port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(2)
        sock.connect((target, port))
        banner = sock.recv(1024).decode('utf-8', errors='ignore')
        sock.close()
        return banner.strip()
    except:
        return None
    
    
    
    
    
def vernerability_scan(target):
    print(f"scanning {target} for vulnerabilities...")
    nm = nmap.PortScanner()
    try:
        nm.scan(hosts=target, arguments='-O -sV --script=vuln')
        return nm[target]
    except Exception as e:
        print(f"Error scanning {target}: {e}")
        return None
    
    
    
    
    
    
def network_scan(target,start_port,end_port):
    print(f"Starting network scan on target {target}...")
    start_time = datetime.now()
    open_ports = port_scan(target, start_port, end_port)
    if open_ports:
        print(f"Open ports on {target}: {open_ports}")
    else:
        print(f"No open ports found on {target}.")

    for port in open_ports:
        banner = banner_grabbing(target, port)
        if banner:
            print(f"Banner for port {port}: {banner}")
        else:
            print(f"No banner found for port {port}.")
    
    vuln_info = vernerability_scan(target)
    if vuln_info:
        if "hostname" in vuln_info:
            print(f"Hostname: {vuln_info['hostname']}")
            
        if "osmatch" in vuln_info:
            print(f"OS Match: {vuln_info['osmatch']}")
            
        if "vulns" in vuln_info:
            print(f"vulnerabilities : {vuln_info['vulns']}")
            
    else:
        print(f"No vulnerability information found for {target}.")
        
    end_time = datetime.now()
    print(f"Network scan completed in {end_time - start_time}.")
    
    
    
    
    
    
    
    if __name__ == "__main__": 
        target_ip = input("Enter the target IP address or hostname: ")
        start_port = int(input("Enter the starting port number: "))
        end_port = int(input("Enter the ending port number: ")) 
            
        network_scan(target_ip, start_port, end_port)