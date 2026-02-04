# Storage Server

> Hardware specs: [inventory.md](../inventory.md#server2)

**Hostname:** `<!-- TODO -->`
**IP Address:** <!-- TODO -->

## Storage
<!-- TODO: Describe your storage layout -->
- Boot drive: <!-- TODO -->
- Data drives: <!-- TODO: e.g., 2x4 TB HDDs, ZFS mirror -->

## OS
<!-- TODO: e.g., TrueNAS SCALE, Unraid, Ubuntu -->

## Responsibilities
<!-- TODO: List what this server handles -->
- File storage
- Application hosting
- Backups
- Network shares (NFS and SMB)

## Network Shares

### NFS Shares

| Name | Path | Purpose | Allowed Hosts |
|------|------|---------|---------------|
<!-- TODO: Add your NFS shares -->

**Security note:** Restrict NFS access to specific IPs to prevent exposure via VPN subnet routing.

### SMB Shares

| Name | Path | Purpose |
|------|------|---------|
<!-- TODO: Add your SMB shares -->

**Mount example (Linux):**
```bash
# Mount an SMB share
sudo mount -t cifs //<SERVER_IP>/<SHARE_NAME> /mnt/share -o username=<user>
```

## Services & Access URLs

<!-- TODO: Add your services -->

### Core Applications
<!-- TODO: List services with URLs -->

### Utility Services
<!-- TODO: List utility services -->

## Scheduled Tasks

### S.M.A.R.T Tests (Cron Jobs)

<!-- TODO: Document your drive health monitoring -->

**Important:** Use full paths in cron commands (e.g., `/usr/sbin/smartctl`) as cron runs with minimal PATH.

| Test | Schedule | Time |
|------|----------|------|
| Short | <!-- TODO --> | <!-- TODO --> |
| Long | <!-- TODO --> | <!-- TODO --> |

### ZFS Scrub

<!-- TODO: Document your scrub schedule if using ZFS -->

| Setting | Value |
|---------|-------|
| Schedule | <!-- TODO --> |
| Threshold | <!-- TODO --> |

## Availability
<!-- TODO: Describe availability expectations -->
- Can be powered down to save energy
- Scheduled maintenance tasks run overnight

## Design Notes
- All critical infrastructure should NOT depend on this server
- This server can be shut down without breaking core network services
<!-- TODO: Adjust to your design philosophy -->
