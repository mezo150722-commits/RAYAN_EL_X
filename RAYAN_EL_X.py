#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import sys
import requests
from datetime import datetime

# ===================== COLORS =====================
class C:
    RESET   = "\033[0m"
    BOLD    = "\033[1m"
    DIM     = "\033[2m"
    RED     = "\033[91m"
    GREEN   = "\033[92m"
    YELLOW  = "\033[93m"
    BLUE    = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN    = "\033[96m"
    WHITE   = "\033[97m"
    BG_BLUE = "\033[44m"
    BG_BLACK= "\033[40m"

# ===================== CONFIG =====================
TOOL_NAME = "RAYAN_EL_X"
VERSION   = "2.0"

# ===================== HELPERS =====================
def clear():
    os.system('clear')

def pause():
    input(f"\n{C.DIM}Press Enter to return...{C.RESET}")

def get_my_ip():
    try:
        return requests.get("https://api.ipify.org?format=json", timeout=5).json()["ip"]
    except:
        return None

def banner():
    clear()
    print(f"{C.CYAN}{C.BOLD}")
    print("  ██████╗  █████╗ ██╗   ██╗ █████╗ ███╗   ██╗")
    print("  ██╔══██╗██╔══██╗╚██╗ ██╔╝██╔══██╗████╗  ██║")
    print("  ██████╔╝███████║ ╚████╔╝ ███████║██╔██╗ ██║")
    print("  ██╔══██╗██╔══██║  ╚██╔╝  ██╔══██║██║╚██╗██║")
    print("  ██║  ██║██║  ██║   ██║   ██║  ██║██║ ╚████║")
    print("  ╚═╝  ╚═╝╚═╝  ╚═╝   ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═══╝")
    print(f"{C.MAGENTA}              E L   X   {C.DIM}v{VERSION}{C.RESET}")
    print(f"{C.BLUE}{'━' * 50}{C.RESET}")

# ===================== 1. IP TRACKER =====================
def track_ip():
    banner()
    print(f"{C.YELLOW}[ IP TRACKER ]{C.RESET}\n")
    ip = input(f"{C.CYAN}Enter IP (leave empty for yours): {C.RESET}").strip()
    if not ip:
        ip = get_my_ip()
        if not ip:
            print(f"{C.RED}[!] Could not get your IP.{C.RESET}")
            return pause()
        print(f"{C.GREEN}[+] Your IP: {ip}{C.RESET}")

    url = f"http://ip-api.com/json/{ip}?fields=status,message,country,regionName,city,isp,org,lat,lon,query"
    print(f"{C.DIM}Fetching...{C.RESET}")
    try:
        data = requests.get(url, timeout=8).json()
        if data.get("status") == "success":
            print(f"\n{C.GREEN}{'━' * 50}{C.RESET}")
            print(f"{C.BOLD}IP        :{C.RESET} {data.get('query')}")
            print(f"{C.BOLD}Country   :{C.RESET} {data.get('country')}")
            print(f"{C.BOLD}Region    :{C.RESET} {data.get('regionName')}")
            print(f"{C.BOLD}City      :{C.RESET} {data.get('city')}")
            print(f"{C.BOLD}ISP       :{C.RESET} {data.get('isp')}")
            print(f"{C.BOLD}Coords    :{C.RESET} {data.get('lat')}, {data.get('lon')}")
            print(f"{C.BOLD}Map       :{C.RESET} {C.BLUE}https://www.google.com/maps?q={data.get('lat')},{data.get('lon')}{C.RESET}")
            print(f"{C.GREEN}{'━' * 50}{C.RESET}")
        else:
            print(f"{C.RED}[!] Failed: {data.get('message')}{C.RESET}")
    except Exception as e:
        print(f"{C.RED}[!] Error: {e}{C.RESET}")
    pause()

# ===================== 2. PHONE TRACKER =====================
def track_phone():
    banner()
    print(f"{C.YELLOW}[ PHONE TRACKER ]{C.RESET}\n")
    number = input(f"{C.CYAN}Enter phone (e.g. +201234567890): {C.RESET}").strip()
    if not number.startswith("+"):
        print(f"{C.RED}[!] Must start with +{C.RESET}")
        return pause()

    print(f"\n{C.GREEN}{'━' * 50}{C.RESET}")
    print(f"{C.BOLD}Number      :{C.RESET} {number}")
    print(f"{C.BOLD}Country Code:{C.RESET} +{number[1:3]}")
    print(f"{C.DIM}Note: For accurate data, get a free API key from numverify.com{C.RESET}")
    print(f"{C.GREEN}{'━' * 50}{C.RESET}")
    pause()

# ===================== 3. USERNAME CHECKER =====================
def check_username():
    banner()
    print(f"{C.YELLOW}[ USERNAME CHECKER ]{C.RESET}\n")
    username = input(f"{C.CYAN}Enter username: {C.RESET}").strip()
    if not username:
        return pause()

    sites = {
        "GitHub":    f"https://github.com/{username}",
        "Twitter":   f"https://twitter.com/{username}",
        "Instagram": f"https://instagram.com/{username}",
        "Reddit":    f"https://reddit.com/user/{username}",
        "TikTok":    f"https://tiktok.com/@{username}",
        "Telegram":  f"https://t.me/{username}",
    }
    headers = {"User-Agent": "Mozilla/5.0"}
    print(f"\n{C.DIM}Scanning {username}...{C.RESET}\n")
    for name, url in sites.items():
        try:
            r = requests.get(url, headers=headers, timeout=8, allow_redirects=False)
            if r.status_code == 200:
                print(f"  {C.GREEN}[✓]{C.RESET} {name:<10} {C.GREEN}Found (verify manually){C.RESET}")
            elif r.status_code == 404:
                print(f"  {C.RED}[✗]{C.RESET} {name:<10} {C.RED}Not found{C.RESET}")
            else:
                print(f"  {C.YELLOW}[?]{C.RESET} {name:<10} {C.YELLOW}Status {r.status_code}{C.RESET}")
        except Exception:
            print(f"  {C.RED}[!]{C.RESET} {name:<10} {C.RED}Request failed{C.RESET}")
    pause()

# ===================== 4. SYSTEM INFO =====================
def system_info():
    banner()
    print(f"{C.YELLOW}[ SYSTEM INFO ]{C.RESET}\n")
    print(f"{C.GREEN}{'━' * 50}{C.RESET}")
    print(f"{C.BOLD}Tool      :{C.RESET} {TOOL_NAME}")
    print(f"{C.BOLD}Version   :{C.RESET} {VERSION}")
    print(f"{C.BOLD}Date      :{C.RESET} {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{C.BOLD}Python    :{C.RESET} {sys.version.split()[0]}")
    print(f"{C.BOLD}Platform  :{C.RESET} {sys.platform}")
    print(f"{C.GREEN}{'━' * 50}{C.RESET}")
    pause()

# ===================== 5. UPDATE TOOL =====================
def update_tool():
    banner()
    print(f"{C.YELLOW}[ UPDATE ]{C.RESET}\n")
    print(f"{C.DIM}Updating packages...{C.RESET}")
    os.system("pkg update -y && pkg upgrade -y")
    print(f"\n{C.DIM}Updating Python libs...{C.RESET}")
    os.system("pip install --upgrade requests")
    print(f"\n{C.GREEN}[+] Done.{C.RESET}")
    pause()

# ===================== MAIN MENU =====================
def main_menu():
    while True:
        banner()
        print(f"{C.BOLD}{C.WHITE}  [ MAIN MENU ]{C.RESET}\n")
        print(f"  {C.CYAN}[1]{C.RESET} IP Tracker")
        print(f"  {C.CYAN}[2]{C.RESET} Phone Tracker")
        print(f"  {C.CYAN}[3]{C.RESET} Username Checker")
        print(f"  {C.CYAN}[4]{C.RESET} System Info")
        print(f"  {C.CYAN}[5]{C.RESET} Update Tool")
        print(f"  {C.RED}[0]{C.RESET} Exit")
        print(f"{C.BLUE}{'━' * 50}{C.RESET}")
        choice = input(f"{C.MAGENTA}└─> {C.RESET}").strip()

        if choice == "1":   track_ip()
        elif choice == "2": track_phone()
        elif choice == "3": check_username()
        elif choice == "4": system_info()
        elif choice == "5": update_tool()
        elif choice == "0":
            print(f"\n{C.CYAN}Goodbye from {TOOL_NAME}.{C.RESET}")
            break
        else:
            print(f"{C.RED}[!] Invalid choice.{C.RESET}")
            pause()

# ===================== ENTRY =====================
if __name__ == "__main__":
    try:
        main_menu()
    except KeyboardInterrupt:
        print(f"\n{C.RED}Interrupted.{C.RESET}")
