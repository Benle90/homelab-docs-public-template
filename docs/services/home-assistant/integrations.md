# Home Assistant -- Integrations

**Last Updated:** YYYY-MM-DD
**Status:** <!-- TODO -->

## 1. Integration Principles

- **Local-first:** Prefer integrations that work without cloud
- **Minimal permissions:** Only grant what's needed
- **Document credentials:** Note where API keys are stored (password manager, not here!)
- **Test after updates:** Integrations can break on HA updates

---

## 2. Core Integrations

<!-- TODO: Add your integrations. Examples below: -->

### Zigbee Home Automation (ZHA)
- **Purpose:** Control Zigbee devices (sensors, lights, plugs)
- **Coordinator:** <!-- TODO: e.g., Sonoff ZBDongle-P -->
- **Channel:** <!-- TODO -->
- **Device count:** <!-- TODO -->

### Mobile App
- **Purpose:** Push notifications, location tracking, sensor data
- **Devices:** <!-- TODO: List family devices -->

### Weather
- **Purpose:** Outdoor conditions for automations
- **Provider:** <!-- TODO: e.g., OpenWeatherMap, Met.no -->

---

## 3. Device Ecosystem

### Hubs & Border Routers

| Hub | Protocol | Role | Connected Devices |
|-----|----------|------|-------------------|
<!-- TODO: Add your hubs -->

### Voice Assistants

| Device | Location | Integration | Primary Use |
|--------|----------|-------------|-------------|
<!-- TODO: Add your voice assistants -->

### Sensors by Room

<!-- TODO: Add your sensors organized by room -->

| Room | Device | Type | Connection |
|------|--------|------|------------|
<!-- TODO -->

### Lights by Room

| Room | Device | Connection |
|------|--------|------------|
<!-- TODO -->

---

## 4. Network Integrations

<!-- TODO: Add network-related integrations -->

### Router Integration
- **Purpose:** Internet connectivity monitoring, device tracking
- **Integration:** <!-- TODO: e.g., FritzBox, UniFi, etc. -->

---

## 5. Monitoring Integrations

### Network UPS Tools (NUT)
<!-- TODO: Remove if not using UPS -->
- **Purpose:** UPS monitoring
- **Server:** <!-- TODO -->

### System Monitor
- **Purpose:** HA host resource monitoring (CPU, RAM, disk)

---

## 6. Media Integrations

<!-- TODO: Add media integrations -->

| Integration | Purpose | Devices |
|-------------|---------|---------|
<!-- TODO: e.g., LG webOS, Chromecast, Sonos -->

---

## 7. HACS (Community Store)

<!-- TODO: List HACS integrations and frontend cards -->

| Integration | Purpose | Status |
|-------------|---------|--------|
<!-- TODO -->

---

## 8. Credentials Management

- **API keys:** Stored in password manager (NOT in documentation)
- **App passwords:** Used for CalDAV/CardDAV clients
- **OAuth tokens:** Managed by HA integration UI

---

## 9. Recovery Checklist

When restoring HA, re-pair/reconfigure integrations in this order:

1. **Zigbee coordinator** - USB device must be passed through first
2. **Mobile App** - Reinstall companion app, re-register devices
3. **Network integrations** - Router, DNS
4. **Cloud integrations** - Re-authenticate if needed
5. **HACS** - Reinstall custom integrations

---

## 10. Related Documentation

- Architecture: [home_assistant.md](home_assistant.md)
- Automations: [ha_automations.md](ha_automations.md)
- Hardware: [inventory.md](../inventory.md)
