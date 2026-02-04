# Current State Documentation

**Last Updated:** YYYY-MM-DD
**Status:** <!-- TODO: e.g., "Pre-migration baseline" or "Operational" -->

This document describes what is **actually running today**, before any migration to the goal architecture described in the other documentation files.

---

## Infrastructure Overview

<!-- TODO: Add a section for each server you have -->

### Server 1: [Name] {#server1}
**Status:** <!-- TODO: Describe current state -->

**Hostname:** `<!-- TODO -->`
**IP Address:** <!-- TODO -->

**Hardware:** See [inventory.md](inventory.md#server1) for full specs
**OS:** <!-- TODO -->

**Services Currently Running:**
<!-- TODO: List each service with:
- **Service Name** - Brief purpose
  - URL: http://IP:PORT/
-->

---

### Server 2: [Name] {#server2}
**Status:** <!-- TODO: Describe current state -->

**Hostname:** `<!-- TODO -->`
**IP Address:** <!-- TODO -->

**Hardware:** See [inventory.md](inventory.md#server2) for full specs
**OS:** <!-- TODO -->

**Services Currently Running:**
<!-- TODO: List each service -->

---

## Network Configuration

**LAN:** <!-- TODO: e.g., 192.168.1.0/24 -->
**Gateway:** <!-- TODO -->

**Server IP Addresses:**
<!-- TODO: List all server IPs -->

**DNS Setup:**
- **Current Primary:** <!-- TODO -->
- **Fallback:** <!-- TODO -->

**Access Methods:**
- **VPN:** <!-- TODO: e.g., Tailscale, WireGuard -->
- **Tunnel:** <!-- TODO: e.g., Cloudflare Tunnel -->
- **LAN:** Direct access when home

**Security:**
- No port forwarding
- No public SSH
- Admin access via VPN
<!-- TODO: Adjust to your setup -->

---

## Critical Gaps vs Goal State

<!-- TODO: Document what's wrong with your current setup vs where you want to be -->

### 1. [Gap Title]
**Current:** <!-- TODO -->
**Goal:** <!-- TODO -->
**Risk:** <!-- TODO -->

### 2. [Gap Title]
**Current:** <!-- TODO -->
**Goal:** <!-- TODO -->
**Impact:** <!-- TODO -->

---

## Backup Status

<!-- TODO: Document backup status for each server/service -->

### Server 1
- **Status:** <!-- TODO: Configured / Not configured -->
- **Method:** <!-- TODO: vzdump, rsync, etc. -->
- **Schedule:** <!-- TODO -->
- **Tested:** <!-- TODO: Yes / No -->

### Server 2
- **Status:** <!-- TODO -->
- **Method:** <!-- TODO -->

### Application Data
- **Snapshots:** <!-- TODO -->
- **Offsite:** <!-- TODO -->

---

## Notes

<!-- TODO: Any other context about your current state -->
- Approach: Careful, step-by-step, verify everything
- Priority: Don't break daily-use services
- Philosophy: If not documented, it doesn't exist

---

**Next Steps:**
1. <!-- TODO -->
2. <!-- TODO -->
3. <!-- TODO -->
