Network Scanner and Vulnerability Assessment Tool
Overview

The Network Scanner and Vulnerability Assessment Tool is a Python-based cybersecurity project designed to identify active network services, detect open ports, gather service information, and perform basic vulnerability assessments. The tool combines socket programming and Nmap to provide insights into the security posture of a target host.

This project is intended for educational purposes and authorized security assessments on systems you own or have permission to test.

Features
TCP Port Scanning
Open Port Detection
Banner Grabbing
Service Enumeration
Operating System Detection
Vulnerability Assessment using Nmap NSE Scripts
Scan Duration Tracking
Host Information Collection
Command-Line Interface

Prerequisites

Before running the project, install the following:

Python

Download and install Python 3:

python --version
Nmap

Install Nmap:

Windows

Download from:

Nmap Official Website

Linux (Debian/Kali/Ubuntu)
sudo apt update
sudo apt install nmap
Verify Installation
nmap --version
Installation
Clone the Repository
git clone https://github.com/busyboy69/Simple-network-scanner
cd network-scanner

Usage

Run the scanner:

python network_scanner.py
