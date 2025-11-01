#!/bin/bash
# setup.sh
# Installs all necessary dependencies for the project on CentOS 9.
# This  works whether run as root or as a regular user.

# Check for root privileges
if [ "$EUID" -eq 0 ]; then
  echo "--- [Running as root] ---"
  SUDO_CMD="" # Sudo is not needed
else
  echo "--- [Running as regular user] ---"
  SUDO_CMD="sudo" # Will use sudo
  echo "This script will install Python 3 cryptography, tcpdump, and nmap-ncat."
  echo "You may be prompted for your password."
fi

# Install Python cryptography library
echo "[+] Installing Python cryptography..."
$SUDO_CMD dnf install -y python3-cryptography

# Install network tools
# nmap-ncat provides 'nc' (netcat)
# tcpdump is for packet sniffing
echo "[+] Installing network tools (tcpdump, nmap-ncat)..."
$SUDO_CMD dnf install -y tcpdump nmap-ncat

echo "[+] Creating 'logs' directory..."
mkdir -p logs
touch logs/chat.log

echo "--- [Setup Complete] ---"
echo "All dependencies are installed. You can now run ./launch.sh"

