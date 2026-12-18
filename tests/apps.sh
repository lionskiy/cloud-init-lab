#!/bin/bash
set -euo pipefail
cd /project
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq
apt-get install -y --no-install-recommends gnupg >/tmp/packages.log
useradd -m -s /bin/bash labdesk
sed -n '/^tmp=$(mktemp/,$p' src/desktop.sh >/tmp/app-install
aptget(){ apt-get -o Acquire::Retries=2 "$@" >>/tmp/packages.log; }
source /tmp/app-install
