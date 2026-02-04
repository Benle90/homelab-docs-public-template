# Backup Strategy - Complete Documentation

**Last Updated:** YYYY-MM-DD
**Status:** <!-- TODO: Configured / In progress / Not started -->

This document describes the complete backup strategy for the homelab.

---

## Philosophy

> If it's not documented, it does not exist.
> If it's not backed up, it will be lost.
> If it's not tested, it won't work when you need it.

---

## Backup Layers

### Layer 1: Local Snapshots
- **ZFS/BTRFS snapshots** on storage server
- Protects against: accidental deletion, file corruption
- **Not a backup:** Still on same hardware

### Layer 2: VM/Application Backups
- **Hypervisor VM backups** to storage server
- **Application** automated backups (HA, Nextcloud, etc.)
- Protects against: VM corruption, misconfiguration, service failure

### Layer 3: Offsite Storage
- **Cloud object storage** (B2, Storj, S3, etc.)
- Protects against: hardware failure, fire, theft, natural disaster

### Layer 4: Documentation
- **This repository** (markdown files)
- Recovery procedures and configuration details
- **Critical:** Without docs, you can't rebuild

---

## Hypervisor Backup Configuration

### Storage Setup

<!-- TODO: Document your backup storage -->

**Backup destination:**
- **Server:** <!-- TODO -->
- **Path:** <!-- TODO -->
- **Quota:** <!-- TODO -->

**Security:**
<!-- TODO: Document access restrictions -->

### Backup Schedule

<!-- TODO: Document your backup schedule -->

| Setting | Value |
|---------|-------|
| Schedule | <!-- TODO: e.g., Daily at 21:00 --> |
| VMs included | <!-- TODO --> |
| Retention | <!-- TODO: e.g., Keep last 14 --> |
| Compression | <!-- TODO: e.g., ZSTD --> |
| Mode | <!-- TODO: e.g., Snapshot --> |

---

## Storage Server Config Backup

### Current Status
- **Status:** <!-- TODO -->
- **Frequency:** <!-- TODO -->

---

## Offsite Backup Configuration

<!-- TODO: Document your offsite backup setup -->

### Backup Destination 1

| Setting | Value |
|---------|-------|
| Provider | <!-- TODO: e.g., Backblaze B2 --> |
| Schedule | <!-- TODO --> |
| Grace period | <!-- TODO --> |
| Monitoring | <!-- TODO: Healthchecks.io? --> |

**What syncs:** <!-- TODO -->

### Backup Destination 2 (if applicable)

| Setting | Value |
|---------|-------|
| Provider | <!-- TODO: e.g., Storj --> |
| Schedule | <!-- TODO --> |
| Grace period | <!-- TODO --> |

**What syncs:** <!-- TODO -->

---

## Application Backups

<!-- TODO: Document backup strategy for each application -->

### Home Assistant
- **Method:** <!-- TODO -->
- **Schedule:** <!-- TODO -->
- **Destination:** <!-- TODO -->

### Photo Library (Immich)
- **Data:** <!-- TODO -->
- **Offsite:** <!-- TODO -->

### File Sync (Nextcloud)
- **Data:** <!-- TODO -->
- **Offsite:** <!-- TODO -->

---

## Monitoring

All backup tasks should be monitored. See [monitoring.md](../services/monitoring.md).

---

## Recovery Procedures

- [proxmox-backup-restore.md](proxmox-backup-restore.md) - Hypervisor recovery
- [truenas-backup-restore.md](truenas-backup-restore.md) - Storage recovery
- [disaster-recovery.md](disaster-recovery.md) - Full disaster planning

---

## Testing Schedule

### Monthly
- [ ] Verify backups are running
- [ ] Check backup storage space usage
- [ ] Verify offsite sync completing

### Quarterly
- [ ] Full VM restore test
- [ ] Test offsite data retrieval
- [ ] Verify data integrity

### Annually
- [ ] Full disaster recovery simulation
- [ ] Update all documentation
- [ ] Review retention policies
- [ ] Review offsite backup costs

---

## Important Notes

- **Power management:** Schedule backups when servers are running
- **Network security:** Restrict NFS/backup access to specific IPs
- **Storage quota:** Set limits to prevent runaway disk usage
- **Task coordination:** Stagger backup tasks to avoid conflicts
- **Philosophy:** Better to have backups we don't need than need backups we don't have

---

**Last manual backup verification:** <!-- TODO -->
**Last restore test:** <!-- TODO -->
**Last disaster recovery drill:** <!-- TODO -->
