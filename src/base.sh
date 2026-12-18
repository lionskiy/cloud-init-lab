#!/usr/bin/env bash
set -Eeuo pipefail
export DEBIAN_FRONTEND=noninteractive
[[ $(id -u) == 0 ]] || { echo 'Run as root' >&2; exit 1; }
. /etc/os-release
[[ $ID == ubuntu && $VERSION_ID == 24.04 && $(dpkg --print-architecture) == amd64 ]] ||
  { echo 'Requires fresh Ubuntu 24.04 amd64' >&2; exit 1; }
exec 9>/run/cloud-lab.lock
flock -w 1200 9
export NEEDRESTART_MODE=a
aptget() { apt-get -o Acquire::Retries=4 -o DPkg::Lock::Timeout=300 "$@"; }
aptget -o APT::Update::Error-Mode=any update
