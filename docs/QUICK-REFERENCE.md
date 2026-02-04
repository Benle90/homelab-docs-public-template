# Quick Reference Guide

**Last Updated:** YYYY-MM-DD

Quick access to frequently needed information. Keep this file updated as things change.

---

## Network Information

### LAN Configuration
- **Subnet:** <!-- TODO: e.g., 192.168.1.0/24 -->
- **Gateway:** <!-- TODO: e.g., 192.168.1.1 -->
- **DNS Primary:** <!-- TODO: e.g., AdGuard Home / Pi-hole -->
- **DNS Secondary:** <!-- TODO: e.g., Router fallback -->

### IP Addresses

| Device/Service | IP Address | Notes |
|----------------|------------|-------|
| Router/Gateway | <!-- TODO --> | |
| Server 1 | <!-- TODO --> | <!-- TODO: role --> |
| Server 2 | <!-- TODO --> | <!-- TODO: role --> |
<!-- TODO: Add your devices -->

---

## Access Methods

### Web Interfaces

#### Infrastructure Management
| Service | URL | Location | Access Method |
|---------|-----|----------|---------------|
<!-- TODO: Add your infrastructure UIs (Proxmox, TrueNAS, Portainer, etc.) -->

#### Monitoring & Network Services
| Service | URL | Location | Access Method |
|---------|-----|----------|---------------|
<!-- TODO: Add monitoring services (Uptime Kuma, AdGuard, etc.) -->

#### Core Applications
| Service | URL | Location | Access Method |
|---------|-----|----------|---------------|
<!-- TODO: Add your applications (Nextcloud, Immich, Jellyfin, etc.) -->

#### Utility Services
| Service | URL | Location | Access Method |
|---------|-----|----------|---------------|
<!-- TODO: Add utility services -->

### Remote Access

**Tailscale / WireGuard / VPN:**
- <!-- TODO: Describe your remote access setup -->

**Reverse Proxy / Tunnel:**
- <!-- TODO: Describe external access (Cloudflare Tunnel, Nginx Proxy Manager, etc.) -->

**Security Rules:**
- No port forwarding on router
- No public SSH access
- Admin access only via VPN
<!-- TODO: Adjust to match your security posture -->

---

## Hardware Quick Reference

> Full specs: [Hardware Inventory](inventory.md) (single source of truth)

### Server 1
- **Purpose:** <!-- TODO -->
- **Power:** <!-- TODO: Always-on / On-demand -->

### Server 2
- **Purpose:** <!-- TODO -->
- **Power:** <!-- TODO: Always-on / On-demand -->

---

## Critical Services

| Service | Current Location | Priority | Daily Use? |
|---------|-----------------|----------|------------|
<!-- TODO: List your critical services -->

---

## Backup Locations

<!-- TODO: Fill in your backup configuration -->

### VM Backups
- **Storage:** <!-- TODO: NFS share, local, etc. -->
- **Schedule:** <!-- TODO: Daily/Weekly -->
- **Retention:** <!-- TODO: How many backups kept -->

### Application Data
- **Snapshots:** <!-- TODO: ZFS, BTRFS, etc. -->
- **Offsite:** <!-- TODO: B2, Storj, S3, etc. -->

---

## Common Commands

### Proxmox (via SSH or Shell)
```bash
# List all VMs
qm list

# Start a VM
qm start <VMID>

# Stop a VM
qm stop <VMID>

# List backups
vzdump --list

# Check NFS mount
df -h | grep nfs
```

### TrueNAS (via SSH or Shell)
```bash
# Check ZFS pool status
zpool status

# List snapshots
zfs list -t snapshot

# Check available space
zfs list
```

### Docker
```bash
# List running containers
docker ps

# Check logs
docker logs <container_name>

# Restart a container
docker restart <container_name>
```

### Storage & Disk Health
```bash
# Check S.M.A.R.T. status
smartctl -A /dev/sda              # Full S.M.A.R.T. attributes
smartctl -H /dev/sda              # Quick health check (PASSED/FAILED)

# ZFS pool health
zpool status                      # Pool status and errors
zpool list                        # Pool capacity overview
zfs list -o name,used,avail,refer # Dataset usage

# Disk usage
df -h                             # Filesystem usage
du -sh /path/*                    # Directory sizes
lsblk                             # Block device tree
```

### Networking
```bash
# Interface and IP info
ip a                              # All interfaces and IPs
ip r                              # Routing table

# Active connections and listening ports
ss -tulpn                         # TCP/UDP listeners with process names

# Connectivity tests
ping -c 4 <GATEWAY_IP>            # Test gateway
ping -c 4 1.1.1.1                 # Test internet
nslookup google.com               # Test DNS resolution

# Check NFS mounts
showmount -e <NAS_IP>             # List NFS exports
mount | grep nfs                  # Currently mounted NFS shares
```

### Services & Logs
```bash
# Systemd service management
systemctl status <service>        # Service status
systemctl restart <service>       # Restart service
systemctl enable <service>        # Enable on boot

# Log viewing
journalctl -u <service> -f        # Follow service logs
journalctl -u <service> --since "1 hour ago"
dmesg -T | tail -50               # Recent kernel messages (with timestamps)

# Docker logs (with options)
docker logs -f <container>        # Follow logs
docker logs --tail 100 <container> # Last 100 lines
```

### Proxmox Specific
```bash
# Cluster and node info
pvesh get /nodes                  # List nodes
pvecm status                      # Cluster status (if clustered)

# Task and backup info
pveam list local                  # Available templates
pvesm status                      # Storage status

# VM disk info
qm config <VMID>                  # VM configuration
```

### fail2ban
```bash
# Status
fail2ban-client status            # List active jails
fail2ban-client status sshd       # SSH jail status + banned IPs

# Manage bans
fail2ban-client unban <IP>        # Unban specific IP
fail2ban-client unban --all       # Unban all IPs

# After config changes
fail2ban-client reload            # Reload configuration
systemctl restart fail2ban        # Full restart
```

---

## Emergency Resources

### When Things Break

**Priority Order:**
1. Check this documentation first
2. Check service logs
3. Check monitoring dashboard for status
4. Restart the service
5. Check backup availability
6. Ask for help (forums, Claude, etc.)

### Useful Resources
- **Proxmox Docs:** https://pve.proxmox.com/wiki/Main_Page
- **TrueNAS Docs:** https://www.truenas.com/docs/
- **Home Assistant Docs:** https://www.home-assistant.io/docs/
- **Your Homelab Docs:** (This repository!)

### Support Communities
- r/homelab
- r/selfhosted
- Proxmox Forums
- TrueNAS Forums
- Home Assistant Community

---

## Quick Decision Tree

### "Should I restart the server?"

**Infrastructure Server (Always-On):**
- Check: Are critical services dependent on it?
- Check: Is DNS running on this server?
- Check: Are any VMs critical right now?
- If all clear: OK to restart

**Storage Server:**
- Check: Is anyone using file sync / photos right now?
- Check: Are automations running that depend on it?
- If all clear: OK to restart

---

## Passwords & Secrets

**DO NOT store passwords in this file!**

Use a password manager (Bitwarden, 1Password, KeePass, etc.)

Store:
- Server admin passwords
- Service admin passwords
- API keys
- VPN auth keys
- Cloud provider credentials

---

**Remember:** Update this file whenever you change IPs, add services, or complete migrations!

**Last Verified:** YYYY-MM-DD
