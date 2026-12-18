if id labdesk >/dev/null 2>&1 && [[ ! -f /var/lib/labdesk-owned ]]; then
  echo 'Existing labdesk user. Refusing to change it.' >&2
  exit 1
fi
if [[ -f /etc/xrdp/xrdp.ini && ! -f /var/lib/labdesk-owned ]]; then
  echo 'Existing xrdp configuration. Use a fresh machine.' >&2
  exit 1
fi
if ! id labdesk >/dev/null 2>&1; then
  useradd -m -s /bin/bash labdesk
  touch /var/lib/labdesk-owned
fi
# Prevent a remote desktop login with this account through SSH.
printf '%s\n' 'DenyUsers labdesk' > /etc/ssh/sshd_config.d/60-labdesk.conf
install -d -m 0755 /run/sshd
sshd -t
if systemctl is-active --quiet ssh.service; then systemctl reload ssh.service; fi
systemctl mask --now xrdp.service
aptget install -y --no-install-recommends xfce4 xfce4-terminal dbus-x11 xrdp xorgxrdp xserver-xorg-core xauth xfonts-base ssl-cert ca-certificates curl gnupg
usermod -aG ssl-cert xrdp
sed -i '/^\[Globals\]/,/^\[/s|^port=.*|port=tcp://127.0.0.1:3389|' /etc/xrdp/xrdp.ini
grep -Fxq 'port=tcp://127.0.0.1:3389' /etc/xrdp/xrdp.ini
printf '%s\n' '#!/bin/sh' 'exec dbus-run-session -- startxfce4' > /home/labdesk/.xsession
chown labdesk:labdesk /home/labdesk/.xsession
chmod 700 /home/labdesk/.xsession
systemctl unmask xrdp.service
systemctl enable xrdp.service
systemctl restart xrdp.service
sleep 2
if [[ $(ss -lntH 'sport = :3389' | awk '{print $4}') != 127.0.0.1:3389 ]]; then
  systemctl disable --now xrdp.service
  echo 'Unexpected xrdp listener' >&2
  exit 1
fi

tmp=$(mktemp -d)
trap 'rm -f "$tmp/ms.asc" "$tmp/moz.asc"; rmdir "$tmp"' EXIT
curl -fsSL --retry 4 --max-time 60 https://packages.microsoft.com/keys/microsoft.asc -o "$tmp/ms.asc"
fingerprint=$(gpg --batch --show-keys --with-colons "$tmp/ms.asc" | awk -F: '$1=="fpr" && !seen++{print $10}')
[[ $fingerprint == BC528686B50D79E339D3721CEB3E94ADBE1229CF ]] || { echo 'Microsoft key mismatch' >&2; exit 1; }
install -m 644 "$tmp/ms.asc" /etc/apt/keyrings/cloud-lab-code.asc
echo 'deb [arch=amd64 signed-by=/etc/apt/keyrings/cloud-lab-code.asc] https://packages.microsoft.com/repos/code stable main' > /etc/apt/sources.list.d/cloud-lab-code.list
curl -fsSL --retry 4 --max-time 60 https://packages.mozilla.org/apt/repo-signing-key.gpg -o "$tmp/moz.asc"
mozk=$(gpg --batch --show-keys --with-colons "$tmp/moz.asc" | awk -F: '$1=="fpr" && !seen++{print $10}')
[[ $mozk == 35BAA0B33E9EB396F59CA838C0BA5CE6DC6315A3 ]] || { echo 'Mozilla key mismatch' >&2; exit 1; }
install -m 644 "$tmp/moz.asc" /etc/apt/keyrings/cloud-lab-firefox.asc
echo 'deb [signed-by=/etc/apt/keyrings/cloud-lab-firefox.asc] https://packages.mozilla.org/apt mozilla main' > /etc/apt/sources.list.d/cloud-lab-firefox.list
printf '%s\n' 'Package: firefox' 'Pin: origin packages.mozilla.org' 'Pin-Priority: 1001' > /etc/apt/preferences.d/cloud-lab-firefox
echo 'code code/add-microsoft-repo boolean false' | debconf-set-selections
aptget -o APT::Update::Error-Mode=any update
aptget install -y --no-install-recommends code firefox fonts-dejavu-core
runuser -u labdesk -- env HOME=/home/labdesk code --install-extension anthropic.claude-code
runuser -u labdesk -- env HOME=/home/labdesk code --list-extensions | grep -Fxi 'anthropic.claude-code'
echo 'Desktop ready. Set a labdesk password over SSH before connecting.'
