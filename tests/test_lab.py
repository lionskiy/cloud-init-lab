import os
import subprocess
import sys
import unittest
from pathlib import Path
from unittest.mock import patch
from types import SimpleNamespace
import urllib.parse

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "docs"))
import receive


class TestLab(unittest.TestCase):
    def test_build(self):
        for name in ("wireguard", "desktop"):
            data = (root / "docs" / (name + ".yaml")).read_text()
            self.assertTrue(data.startswith("#cloud-config\n"))
            self.assertNotIn("api.telegram.org", data)
            self.assertNotIn("ssh_pwauth: true", data)
            command = (root / "src/base.sh").read_text() + (root / ("src/" + name + ".sh")).read_text()
            subprocess.run(["bash", "-n"], input=command, text=True, check=True)

    @patch("receive.subprocess.run")
    def test_profile(self, ssh):
        ip = "192.0.2.1"
        key = "a"*43 + "="
        data = ("[Interface]\nAddress = 10.77.0.2/32\nPrivateKey = "+key+
                "\n\n[Peer]\nPublicKey = "+key+"\nEndpoint = "+ip+
                ":51820\nAllowedIPs = 10.77.0.1/32\nPersistentKeepalive = 25\n").encode()
        ssh.return_value = SimpleNamespace(stdout=data)
        self.assertEqual(receive.download(ip, "root", None), data)
        for extra in [b"PostUp = something\n", b"unrelated"]:
            ssh.return_value = SimpleNamespace(stdout=data+extra)
            with self.assertRaises(ValueError):
                receive.download(ip, "root", None)
        with self.assertRaises(ValueError):
            receive.download("192.0.2.1;exit", "root", None)

    @patch("receive.urllib.request.urlopen")
    def test_telegram(self, post):
        post.return_value.__enter__.return_value.read.return_value = b'{"ok":true}'
        receive.notify("12345", "123:test")
        payload = urllib.parse.parse_qs(post.call_args.kwargs["data"].decode())
        self.assertEqual(payload["chat_id"], ["12345"])
        self.assertIn("wireguard.com/install", payload["text"][0])
        self.assertNotIn("PrivateKey", str(payload))
        self.assertNotIn("123:test", str(payload))
        with self.assertRaises(ValueError):
            receive.notify("-1", "123:test")
