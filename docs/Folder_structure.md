# Documentation Folder Structure

**Last Updated:** YYYY-MM-DD

This document describes the current organization of the homelab documentation.

---

## Current Structure

```
docs/
├── README.md                           # Entry point, documentation overview
├── CHANGELOG.md                        # Track all significant changes
├── QUICK-REFERENCE.md                  # Fast access to IPs, URLs, commands
├── LESSONS-LEARNED.md                  # Mistakes, discoveries, wisdom
├── Folder_structure.md                 # This file - structure reference
│
├── current-state.md                    # What is running RIGHT NOW
├── architecture.md                     # Target/goal architecture
├── network.md                          # Network topology, IPs, firewall
├── inventory.md                        # Hardware inventory (single source of truth)
├── services.md                         # Services overview
│
├── servers/
│   ├── infra-server.md                 # Infrastructure server (always-on)
│   └── storage-server.md              # Storage server
│
├── services/
│   ├── dns.md                          # DNS filtering
│   ├── monitoring.md                   # Monitoring stack
│   ├── nextcloud.md                    # File sync, calendar, contacts
│   ├── immich.md                       # Photo library
│   └── home-assistant/                 # Home automation (subfolder)
│       ├── home_assistant.md           # HA architecture & infrastructure
│       ├── ha_automations.md           # Automation logic & behavior
│       ├── integrations.md             # All configured integrations
│       ├── dashboards.md              # UI/UX design
│       ├── scripts.md                  # Reusable scripts
│       └── configs/
│           └── README.md               # Config file management guide
│
├── recovery/
│   ├── backups.md                      # Recovery overview/index page
│   ├── backup-strategy.md             # Complete backup documentation
│   ├── disaster-recovery.md           # Recovery procedures
│   ├── proxmox-backup-restore.md      # Proxmox-specific recovery
│   └── truenas-backup-restore.md      # TrueNAS-specific recovery
│
├── procedures/
│   └── migration-plan.md              # Service migration procedures
│
├── projects/
│   └── homelab-proxmox.md             # Proxmox learning notes
│
└── templates/
    ├── lesson-learned.md               # Template for LESSONS-LEARNED entries
    └── service-template.md             # Template for new service docs
```

---

## File Categories

### Reference Files (Root Level)

| File | Purpose |
|------|---------|
| `README.md` | Documentation entry point and navigation |
| `CHANGELOG.md` | Track all significant changes |
| `QUICK-REFERENCE.md` | Operational quick-lookups (IPs, URLs, schedules) |
| `LESSONS-LEARNED.md` | Past mistakes and discoveries |
| `inventory.md` | **Hardware inventory - single source of truth** |
| `current-state.md` | What's running now vs goal state |
| `architecture.md` | Target architecture decisions |
| `network.md` | Network configuration |

### Server Documentation (`servers/`)

Physical server hardware and OS configuration. Links to `inventory.md` for hardware specs.

### Service Documentation (`services/`)

Application and service configuration. Each service gets its own file, complex services (like Home Assistant) get a subfolder.

### Recovery Documentation (`recovery/`)

Backup strategies and disaster recovery procedures.

### Procedures (`procedures/`)

One-time or migration procedures. Work that will eventually be "done".

### Templates (`templates/`)

Reusable templates for consistent documentation.

---

## Naming Conventions

- **Regular documentation:** lowercase with hyphens (`backup-strategy.md`)
- **Meta/reference files:** ALL-CAPS (`README.md`, `CHANGELOG.md`)
- **Directories:** lowercase (`services/`, `recovery/`)

---

## Adding New Documentation

| Content Type | Location |
|--------------|----------|
| Hardware | `inventory.md` (always update first) |
| Server config | `servers/` (link to inventory) |
| Service docs | `services/` |
| Backup/recovery | `recovery/` |
| One-time procedures | `procedures/` |
| Quick lookups | `QUICK-REFERENCE.md` |
| Mistakes/lessons | `LESSONS-LEARNED.md` |

When adding a new page, also update `mkdocs.yml` navigation.
