#!/usr/bin/env python3
"""Retrieve a WireGuard profile over SSH, optionally notify your own Telegram chat."""
import argparse
import getpass
import ipaddress
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import urllib.parse
import urllib.request


def download(address, user, key):
    address = str(ipaddress.IPv4Address(address))
    command = ["ssh", "-T", "-o", "ConnectTimeout=15", "-o", "ServerAliveInterval=20"]
    if key:
        command.extend(["-i", str(key.expanduser()), "-o", "IdentitiesOnly=yes"])
    sudo = "" if user == "root" else "sudo -n "
    command += [f"{user}@{address}", f"{sudo}cloud-init status --wait >&2 && "
                f"{sudo}/usr/local/sbin/lab-profile {address}"]
    data = subprocess.run(command, check=True, stdout=subprocess.PIPE, timeout=1800).stdout
    profile = data.decode("ascii")
    if not re.fullmatch(
            r"\[Interface\]\nAddress = 10\.77\.0\.2/32\nPrivateKey = [a-zA-Z0-9+/]{43}=\n\n"
            r"\[Peer\]\nPublicKey = [a-zA-Z0-9+/]{43}=\nEndpoint = "
            + re.escape(address) + r":51820\nAllowedIPs = 10\.77\.0\.1/32\nPersistentKeepalive = 25\n", profile):
        raise ValueError("Unexpected profile. Check cloud-init and SSH shell output.")
    return data


def notify(chat, token):
    if not re.fullmatch(r"[1-9][0-9]{0,15}", chat):
        raise ValueError("Invalid personal chat ID")
    if not re.fullmatch(r"[0-9]+:[a-zA-Z0-9_-]+", token):
        raise ValueError("Invalid token format")
    text = ("Профиль сохранён на компьютере, где запущен receive.py. "
            "Откройте WireGuard и импортируйте lab.conf. "
            "Клиенты: https://www.wireguard.com/install/")
    body = urllib.parse.urlencode({"chat_id": chat, "text": text}).encode()
    url = "https://api.telegram.org/bot" + token + "/sendMessage"
    with urllib.request.urlopen(url, data=body, timeout=12) as result:
        if not json.load(result).get("ok"):
            raise ValueError("Telegram API rejected the request")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ip", type=ipaddress.IPv4Address)
    parser.add_argument("--key", type=Path)
    parser.add_argument("--user", choices=["root", "ubuntu"], default="root")
    parser.add_argument("--chat", help="optional personal Telegram chat ID")
    args = parser.parse_args()
    target = Path("lab.conf")
    if target.exists():
        parser.error("lab.conf already exists. Use a new private directory.")
    try:
        data = download(args.ip, args.user, args.key)
        with os.fdopen(os.open(target, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600), "wb") as file:
            file.write(data)
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        print(f"SSH/profile error: {error}", file=sys.stderr)
        return 1
    print("Saved lab.conf. Keep this file private.")
    if args.chat:
        try:
            if not sys.stdin.isatty():
                raise ValueError("Terminal required")
            notify(args.chat, getpass.getpass("Telegram bot token (hidden): ").strip())
        except Exception:
            print("Telegram notification failed. Check chat ID, token and /start. Profile saved.", file=sys.stderr)
            return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
