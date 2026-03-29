# Name: Mohamed Anwar Basha M
# Roll Number: 727823TUCY026
# Project Name: Metasploit Automation Script
# Date: 29-03-2026

import subprocess
import time
from datetime import datetime

def run_msf_module(module, rhosts, extra_options=""):
    print(f"\n[{datetime.now()}] Roll: 727823TUCY026 - Running {module} against {rhosts}...")
    msf_command = f"use {module}; set RHOSTS {rhosts}; {extra_options} run; exit"
    try:
        result = subprocess.run(['msfconsole', '-q', '-x', msf_command], capture_output=True, text=True, timeout=120)
        return result.stdout
    except subprocess.TimeoutExpired:
        return "[!] Scan timed out."
    except Exception as e:
        return f"[!] Error: {str(e)}"

if __name__ == "__main__":
    target_ip = input("Enter Metasploitable2 IP address: ")
    
    print("\n--- Test Case 1: Automated Port Scan ---")
    print(run_msf_module("auxiliary/scanner/portscan/tcp", target_ip, "set PORTS 21,22,80,445;"))
    
    print("\n--- Test Case 2: FTP Anonymous Login Check ---")
    print(run_msf_module("auxiliary/scanner/ftp/anonymous", target_ip))
    
    print("\n--- Test Case 3: SMB Version Detection ---")
    print(run_msf_module("auxiliary/scanner/smb/smb_version", target_ip))
