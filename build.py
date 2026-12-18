"""Generate self-contained cloud-init documents. No network or third-party packages."""
from pathlib import Path
from textwrap import indent

root = Path(__file__).resolve().parent
for name in ("wireguard", "desktop"):
    program = "".join((root / "src" / (part + ".sh")).read_text() for part in ("base", name))
    script = "/usr/local/sbin/lab-" + name
    document = f"""#cloud-config
write_files:
  - path: {script}
    owner: root:root
    permissions: '0700'
    content: |
{indent(program, '      ')}
runcmd:
  - [bash, {script}]
"""
    (root / "docs" / (name + ".yaml")).write_text(document)
