# Monitoring

**Last Updated:** YYYY-MM-DD
**Status:** <!-- TODO -->

## Philosophy

> Monitoring must stay online even if the storage server is down.

<!-- TODO: Adjust monitoring philosophy to your setup -->

---

## Monitoring Tools

| Tool | Location | Purpose |
|------|----------|---------|
<!-- TODO: Add your monitoring tools. Examples: -->
| Uptime Kuma | <!-- TODO --> | Service availability monitoring |
| Healthchecks.io | External (cloud) | Dead-man switch for backups and heartbeats |
| Home Assistant | <!-- TODO --> | Infrastructure alerts (UPS, network, devices) |

---

## Uptime Kuma

<!-- TODO: Document your Uptime Kuma setup -->

### Instance(s)

| Instance | URL | Purpose |
|----------|-----|---------|
<!-- TODO: Add your instance(s) -->

### Monitors

| Group | Monitor | Purpose |
|-------|---------|---------|
<!-- TODO: Add your monitors -->

### Design
<!-- TODO: Describe your monitoring setup -->
- Notifications via <!-- TODO: email, Discord, Slack, etc. -->
- Dashboard for at-a-glance status

---

## Healthchecks.io

External dead-man switch service. Systems ping Healthchecks.io on schedule; if a ping is missed, you get alerted.

### Checks Overview

| Check | Type | Schedule | Grace | Purpose |
|-------|------|----------|-------|---------|
<!-- TODO: Add your health checks -->

### Check Types

**Heartbeats:** Ping every minute to confirm system is alive. Alert if no ping within grace period.

**Backup monitors:** Ping at backup start (pre-script) and completion (post-script). Alert if:
- No start ping at expected time
- No completion ping within grace period
- Explicit failure reported

### Implementation

**Crontab heartbeat example:**
```bash
# Heartbeat - every minute
*/1 * * * * curl -fsS https://hc-ping.com/<UUID> > /dev/null
```

**Home Assistant heartbeat example:**
```yaml
# Shell command in configuration.yaml
shell_command:
  hc_heartbeat: "curl -fsS https://hc-ping.com/<UUID>"

# Automation pings every minute
- alias: Heartbeat
  triggers:
    - minutes: /1
      trigger: time_pattern
  actions:
    - action: shell_command.hc_heartbeat
```

**Cloud sync pre/post scripts:**
```bash
# Pre-script: Signal start
curl -fsS https://hc-ping.com/<UUID>/start

# Post-script: Signal completion (or /fail on error)
curl -fsS https://hc-ping.com/<UUID>
```

### Schedule Reference

| Cron | OnCalendar | Description |
|------|------------|-------------|
| `*/1 * * * *` | `minutely` | Every minute |
| `30 1 * * *` | `*-*-* 01:30:00` | Daily 01:30 |
| `0 2 * * 0` | `Sun *-*-* 02:00:00` | Sunday 02:00 |

---

## Home Assistant Monitoring

<!-- TODO: Document HA-based monitoring if applicable -->

### UPS Monitoring

| Event | Automation | Cooldown |
|-------|------------|----------|
<!-- TODO: Add UPS monitoring automations -->

### System Health

| Check | Automation | Trigger |
|-------|------------|---------|
<!-- TODO: Add system health checks -->

---

## Alert Destinations

| Source | Destination |
|--------|-------------|
<!-- TODO: Add your alert destinations -->

---

## Verification

### Daily (automated)
- Healthchecks.io dashboard shows all green
- Uptime Kuma shows services up

### Weekly
- Check Healthchecks.io for any grace period warnings

### Monthly
- Verify all heartbeats still pinging
- Test one alert manually (e.g., stop a service briefly)

---

## Troubleshooting

**Heartbeat not pinging?**
```bash
# Test manually
curl -fsS https://hc-ping.com/<UUID>
# Should return "OK"

# Check cron is running
crontab -l | grep hc-ping
```

---

## Related Documentation

<!-- TODO: Add links to relevant docs -->
- [Backup Strategy](../recovery/backup-strategy.md)
