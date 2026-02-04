# Architecture Overview

**Last Updated:** YYYY-MM-DD
**Status:** Goal state

## Design Goals
- Separation of infrastructure and data
- Minimal power usage
- No inbound ports exposed
- Secure remote access
- Easy recovery and migration

<!-- TODO: Adjust these goals to match your priorities -->

## Server Roles

### Infrastructure Server (Always-On)
<!-- TODO: List your always-on server and its responsibilities -->
- Hypervisor (e.g., Proxmox VE)
- DNS
- Monitoring
- Automation
- Access layer (VPN, tunnels)

### Storage Server (On-Demand)
<!-- TODO: List your storage server and its responsibilities -->
- File storage (ZFS, BTRFS, etc.)
- Stateful applications (photo library, file sync)
- Backups

## Logical Architecture

- Infrastructure server is the control plane
- Storage server holds all persistent data
- Infrastructure server can operate independently
- Storage server can be shut down without breaking core services

<!-- TODO: Adjust to match your actual architecture -->

## Current vs Goal State

See [current-state.md](current-state.md) for what is actually running today.
