# Services Overview

This section documents all services running in the homelab.

## Core Services

<!-- TODO: Add your core services. Examples below: -->

### [Home Assistant](services/home-assistant/home_assistant.md)
**Purpose**: Home automation and smart home control
**Status**: <!-- TODO -->
**Location**: <!-- TODO -->

---

### [DNS Filtering](services/dns.md)
**Purpose**: Network-wide ad blocking and DNS management
**Status**: <!-- TODO -->
**Location**: <!-- TODO -->

---

### [Monitoring](services/monitoring.md)
**Purpose**: System monitoring and observability
**Status**: <!-- TODO -->
**Components**: <!-- TODO: e.g., Uptime Kuma, Grafana, Prometheus -->

---

## Media & Storage Services

### [Immich](services/immich.md)
**Purpose**: Photo and video management (Google Photos alternative)
**Status**: <!-- TODO -->
**Location**: <!-- TODO -->

---

### [Nextcloud](services/nextcloud.md)
**Purpose**: File sync and collaboration platform
**Status**: <!-- TODO -->
**Location**: <!-- TODO -->

---

<!-- TODO: Add more services as needed -->

## Service Architecture

> This diagram shows the **goal state**. See [current-state.md](current-state.md) for what's running today.

```
┌─────────────────────────────────────────────────────┐
│ Infrastructure Server (Always-On)                    │
│  ├─ DNS Filtering                                   │
│  ├─ Home Automation                                 │
│  └─ Monitoring & Infrastructure Services            │
└─────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────┐
│ Storage Server (On-Demand)                           │
│  ├─ Photo Library                                   │
│  ├─ File Sync                                       │
│  └─ Storage Services                                │
└─────────────────────────────────────────────────────┘
```

<!-- TODO: Update diagram to match your architecture -->

## Service Status Legend

- **Active**: Running and actively used
- **Active (pre-migration)**: Running but planned to move to a different server
- **Template**: Documentation placeholder, not yet populated with real data
- **Planned**: Not yet deployed
- **Deprecated**: To be removed or replaced
- **Maintenance**: Temporarily offline

---

**Last Updated**: YYYY-MM-DD
