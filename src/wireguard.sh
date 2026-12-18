aptget install -y --no-install-recommends wireguard-tools iproute2
install -d -m 700 /etc/wireguard
umask 077
cd /etc/wireguard
if [[ -f wg0.conf ]] && ! grep -Fxq '# cloud-lab-v1' wg0.conf; then
  echo 'Existing unmanaged wg0.conf. Refusing to replace.' >&2
  exit 1
fi
if [[ ! -f wg0.conf ]]; then
  private=$(wg genkey)
  cat > wg0.conf.new <<CFG
# cloud-lab-v1
[Interface]
Address = 10.77.0.1/24
ListenPort = 51820
PrivateKey = $private
CFG
  mv wg0.conf.new wg0.conf
  unset private
fi
systemctl enable --now wg-quick@wg0
[[ $(wg show wg0 listen-port) == 51820 ]]
ip -4 addr show dev wg0 | grep -q '10.77.0.1/24'
install -m 700 /dev/stdin /usr/local/sbin/lab-profile <<'TOOL'
#!/usr/bin/env bash
set -euo pipefail
umask 077
cd /etc/wireguard
exec 8>/run/cloud-lab-profile.lock
flock -w 15 8
address=$(python3 -c 'from ipaddress import IPv4Address;import sys;print(IPv4Address(sys.argv[1]))' "$1")
server=$(wg show wg0 public-key)
if [[ ! -f lab-client.key ]]; then
  wg genkey > lab-client.new
  mv lab-client.new lab-client.key
fi
peer=$(wg pubkey < lab-client.key)
if ! grep -Fqx "PublicKey = $peer" wg0.conf; then
  if grep -Fq '[Peer]' wg0.conf; then
    echo 'Unexpected peer. Refusing to change an existing tunnel.' >&2
    exit 1
  fi
  cp wg0.conf wg0.pending
  printf '\n[Peer]\nPublicKey = %s\nAllowedIPs = 10.77.0.2/32\n' "$peer" >> wg0.pending
  mv wg0.pending wg0.conf
fi
wg set wg0 peer "$peer" allowed-ips 10.77.0.2/32
cat <<CFG
[Interface]
Address = 10.77.0.2/32
PrivateKey = $(cat lab-client.key)

[Peer]
PublicKey = $server
Endpoint = $address:51820
AllowedIPs = 10.77.0.1/32
PersistentKeepalive = 25
CFG
TOOL
echo 'WireGuard service ready. Obtain the profile over SSH.'
