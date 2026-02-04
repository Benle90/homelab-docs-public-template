# Network Configuration

**Last Updated:** YYYY-MM-DD
**Status:** Current

## LAN
Subnet: <!-- TODO: e.g., 192.168.1.0/24 -->
Gateway: <!-- TODO: e.g., 192.168.1.1 -->

## DNS
Primary: <!-- TODO: e.g., AdGuard Home / Pi-hole -->
Secondary: <!-- TODO: e.g., Router fallback (Cloudflare) -->

## Remote Access
- <!-- TODO: e.g., Tailscale: private/admin access -->
- <!-- TODO: e.g., Cloudflare Tunnel: browser access -->
- <!-- TODO: e.g., WireGuard VPN -->

## Security Rules
- No port forwarding
- No public SSH
- Admin access only via VPN
<!-- TODO: Adjust to your security posture -->

## Firewall Rules

<!-- TODO: Document your firewall configuration. Example below for Proxmox: -->

### Proxmox Firewall

Proxmox firewall is hierarchical: Datacenter -> Node -> VM. Each level must have firewall enabled for rules to apply.

#### Datacenter Level

Default policy for all nodes and VMs.

| # | Dir | Action | Protocol | Source | D.Port | Comment |
|---|-----|--------|----------|--------|--------|---------|
| 0 | out | ACCEPT | - | - | - | Allow outbound |
| 1 | in | DROP | - | - | - | Drop all other |

#### Node: [hostname]

| # | Dir | Action | Protocol | Source | D.Port | Comment |
|---|-----|--------|----------|--------|--------|---------|
<!-- TODO: Add your node firewall rules -->

#### VM: [name]

| # | Dir | Action | Protocol | Source | D.Port | Comment |
|---|-----|--------|----------|--------|--------|---------|
<!-- TODO: Add your VM firewall rules -->

### Key Principles

- **Rule order matters:** Rules are processed top-to-bottom; DROP must be last
- **100.64.0.0/10:** Tailscale CGNAT range for remote access
- **Default deny:** Explicit DROP at end of each ruleset
- **Least privilege:** Only open ports that are needed
