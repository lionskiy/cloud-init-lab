#!/bin/bash
# Isolated Ubuntu 24.04 container, no external network. No systemd or cloud metadata.
set -euo pipefail
cd /project
for role in wireguard desktop; do
  cloud-init schema -c "docs/$role.yaml"
  python3 -c 'import sys,yaml,pathlib; d=yaml.safe_load(open("docs/"+sys.argv[1]+".yaml")); f=d["write_files"][0]; pathlib.Path(f["path"]).write_text(f["content"]); assert d["runcmd"][0]==["bash",f["path"]]' "$role"
done
mkdir -p /run/sshd
touch /var/lib/labdesk-owned
ssh-keygen -A >/dev/null
# Packages preinstalled. Exercise install logic without boot manager or vendor downloads.
function apt-get(){ :; }
systemctl(){
  if [[ $1 == enable && $2 == --now && $3 == wg-quick@wg0 ]]; then
    ip link show wg0 >/dev/null 2>&1 || wg-quick up wg0
  elif [[ $1 == restart && $2 == xrdp.service ]]; then
    /bin/sh /usr/share/xrdp/socksetup
    /usr/sbin/xrdp-sesman 9>&-
    /usr/sbin/xrdp 9>&-
  fi
}
export -f apt-get systemctl
# Exclude the network-dependent VS Code installer.
sed '/^tmp=$(mktemp/,$d' /usr/local/sbin/lab-desktop >/tmp/test-desktop.sh
bash /tmp/test-desktop.sh
ss -lntH 'sport = :3389'
echo 'Loopback-only XRDP OK'
bash /usr/local/sbin/lab-wireguard
umask 077
/usr/local/sbin/lab-profile 127.0.0.1 > /tmp/client.conf
bash /usr/local/sbin/lab-wireguard
/usr/local/sbin/lab-profile 127.0.0.1 >/tmp/again.conf
cmp /tmp/client.conf /tmp/again.conf
test "$(stat -c %a /etc/wireguard/lab-client.key)" = 600
test "$(wg show wg0 peers | wc -l)" = 1
wg-quick strip /tmp/client.conf >/tmp/client.raw
ip link add dev labclient type wireguard
wg setconf labclient /tmp/client.raw
ip link set labclient up
for try in {1..15}; do
  if wg show wg0 latest-handshakes | awk '$2>0 {yes=1} END{exit !yes}'; then
    echo 'WireGuard handshake + repeated provisioning OK'; exit 0
  fi
  sleep 1
done
echo 'No handshake' >&2
exit 1
