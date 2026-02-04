# Homelab Documentation

**Location**: Home
**Purpose**: Recovery, rebuild, long-term maintainability

This repository documents my entire homelab setup with the assumption that **everything may need to be rebuilt from scratch**.

> **First time?** If you just cloned this template, run [Claude Code](https://claude.ai/claude-code) in this directory. It will detect this is a fresh setup and walk you through configuring your homelab documentation. Or, manually fill in the template files starting with `current-state.md` and `inventory.md`. Search for `<!-- TODO` to find all placeholders.

---

## Quick Navigation

### Current State & Planning
- [Current State](current-state.md) - What's deployed right now
- [Quick Reference](QUICK-REFERENCE.md) - IPs, credentials, key commands
- [Hardware Inventory](inventory.md) - All physical hardware
- [Architecture](architecture.md) - Design goals and server roles
- [Changelog](CHANGELOG.md) - All significant changes and decisions
- [Lessons Learned](LESSONS-LEARNED.md) - What worked, what didn't

### Servers
- [Infrastructure Server](servers/infra-server.md) - Always-on services
- [Storage Server](servers/storage-server.md) - Storage & apps

### Network
- [Network Architecture](network.md) - Topology, firewall, routing

### Services
- **[Services Overview](services.md)** - All running services
- [Home Assistant](services/home-assistant/home_assistant.md) - Smart home automation
  - [Automations](services/home-assistant/ha_automations.md)
  - [Integrations](services/home-assistant/integrations.md)
  - [Scripts](services/home-assistant/scripts.md)
  - [Dashboards](services/home-assistant/dashboards.md)
  - [Config Files](services/home-assistant/configs/README.md)
- [DNS Filtering](services/dns.md)
- [Monitoring](services/monitoring.md) - Uptime Kuma, Healthchecks.io
- [Immich](services/immich.md) - Photo management
- [Nextcloud](services/nextcloud.md) - File sync

### Procedures
- [Migration Plan](procedures/migration-plan.md) - Service migration procedures

### Projects
- [Proxmox](projects/homelab-proxmox.md) - Proxmox learning notes and design decisions

### Recovery
- [Recovery Overview](recovery/backups.md) - Backup layers at a glance
- [Backup Strategy](recovery/backup-strategy.md) - Complete backup documentation
- [Disaster Recovery](recovery/disaster-recovery.md) - Full rebuild procedures
- [Proxmox Backup & Restore](recovery/proxmox-backup-restore.md)
- [TrueNAS Backup & Restore](recovery/truenas-backup-restore.md)

---

## Documentation Goals

- **Recovery-grade**: Sufficient to rebuild everything from scratch
- **Decision tracking**: Why things are done this way
- **Living document**: Updated as the homelab evolves
- **Version controlled**: All changes tracked in git

---

## Goal Architecture

> This shows the target state. See [current-state.md](current-state.md) for what's actually running today.

```
┌─────────────────────────────────┐
│ Server 1 (Always-On)            │
│  ├─ Core Infrastructure         │
│  ├─ DNS                         │
│  └─ Automation                  │
└─────────────────────────────────┘
                ↕
┌─────────────────────────────────┐
│ Server 2 (On-Demand)            │
│  ├─ Storage                     │
│  ├─ Stateful Applications       │
│  └─ Backups                     │
└─────────────────────────────────┘
```

<!-- TODO: Replace with your actual architecture diagram -->
