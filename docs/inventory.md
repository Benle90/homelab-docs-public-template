# Hardware Inventory

**Last Updated:** YYYY-MM-DD

**Purpose:** Single source of truth for all physical hardware in the homelab. Other documentation should reference this file rather than duplicating hardware details.

**Linking:** This file uses anchors (e.g., `{#server1}`) so other docs can link to specific items:
```markdown
See [My Server](inventory.md#server1) for hardware details.
```

---

## Servers

### Server 1 {#server1}

| Attribute | Value |
|-----------|-------|
| **Hostname** | `<!-- TODO -->` |
| **IP Address** | <!-- TODO --> |
| **Role** | <!-- TODO: e.g., Always-on infrastructure server --> |
| **OS** | <!-- TODO: e.g., Proxmox VE --> |

**Hardware:**

| Component | Model |
|-----------|-------|
| Type | <!-- TODO: e.g., Mini PC, Custom build, Rack server --> |
| CPU | <!-- TODO --> |
| RAM | <!-- TODO --> |
| Storage | <!-- TODO --> |

**Documentation:** [Server Docs](servers/infra-server.md)

---

### Server 2 {#server2}

| Attribute | Value |
|-----------|-------|
| **Hostname** | `<!-- TODO -->` |
| **IP Address** | <!-- TODO --> |
| **Role** | <!-- TODO: e.g., Storage server --> |
| **OS** | <!-- TODO: e.g., TrueNAS SCALE --> |

**Hardware:**

| Component | Model |
|-----------|-------|
| Type | <!-- TODO --> |
| CPU | <!-- TODO --> |
| RAM | <!-- TODO --> |
| Storage | <!-- TODO --> |

**Documentation:** [Server Docs](servers/storage-server.md)

---

<!-- TODO: Add more servers as needed using the same format -->

## Network Equipment

### Router {#router}

| Attribute | Value |
|-----------|-------|
| **Model** | <!-- TODO --> |
| **IP Address** | <!-- TODO --> |
| **Role** | Gateway, DHCP, fallback DNS |

---

### UPS {#ups}

| Attribute | Value |
|-----------|-------|
| **Model** | <!-- TODO --> |
| **Connected to** | <!-- TODO: Which server --> |
| **Monitored via** | <!-- TODO: NUT, APC, etc. --> |

---

<!-- TODO: Add switches, access points, or other network equipment -->

## Smart Home - Hubs & Coordinators

<!-- TODO: Remove this entire section if you don't use smart home devices -->

### Zigbee Coordinator {#zigbee-coordinator}

| Attribute | Value |
|-----------|-------|
| **Model** | <!-- TODO: e.g., Sonoff ZBDongle-P, Nabu Casa ZBT-2 --> |
| **Connection** | <!-- TODO: USB passthrough to VM --> |
| **Network Channel** | <!-- TODO --> |
| **Role** | <!-- TODO: Primary Zigbee coordinator --> |

---

## Smart Home - Sensors

<!-- TODO: Add your sensors -->

### Temperature & Humidity Sensors {#temp-sensors}

| Location | Brand | Connection |
|----------|-------|------------|
<!-- TODO: Add your sensors -->

---

### Door/Window Sensors {#door-sensors}

| Location | Purpose | Brand |
|----------|---------|-------|
<!-- TODO: Add your sensors -->

---

## Smart Home - Lighting

<!-- TODO: Add your smart lights -->

| Device | Location | Connection |
|--------|----------|------------|
<!-- TODO: Add your lights -->

---

## Smart Home - Other Devices

<!-- TODO: Add smart plugs, buttons, remotes, etc. -->

| Device | Location | Purpose | Connection |
|--------|----------|---------|------------|
<!-- TODO: Add your devices -->

---

## Media & Display

<!-- TODO: Add TVs, speakers, etc. -->

| Device | Location | Integration |
|--------|----------|-------------|
<!-- TODO: Add your media devices -->

---

## Known Issues

<!-- TODO: Document any known hardware issues -->

---

## Related Documentation

- [Quick Reference](QUICK-REFERENCE.md) - IP addresses and URLs
<!-- TODO: Add links to relevant server and service docs -->
