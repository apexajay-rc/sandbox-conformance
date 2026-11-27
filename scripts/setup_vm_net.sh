#!/usr/bin/env bash
set -euo pipefail

if [[ "${EUID}" -ne 0 ]]; then
    echo "Run this script with root privileges (for example: sudo $0)." >&2
    exit 1
fi

# Use a non-loopback address so a sandbox's private 127.0.0.1 cannot be
# mistaken for a connection to a host-side listener.
if ! ip link show dummy0 >/dev/null 2>&1; then
    ip link add dummy0 type dummy
fi

if ! ip -o address show dev dummy0 | grep -q '10\.254\.0\.1/24'; then
    ip address add 10.254.0.1/24 dev dummy0
fi

ip link set dummy0 up
