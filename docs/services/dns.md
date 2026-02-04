# DNS Filtering

**Last Updated:** YYYY-MM-DD
**Status:** <!-- TODO: Active / Planned -->

## Purpose
- DNS filtering
- Ad blocking
- Network-wide protection

## Role
Primary DNS server for the entire LAN.

## Current Location

**Running on:** <!-- TODO: Server name (IP) -->
**URL:** <!-- TODO: http://IP:PORT/ -->
**Software:** <!-- TODO: AdGuard Home / Pi-hole -->

## Planned Location

<!-- TODO: Remove this section if DNS is already where you want it -->
**Goal:** <!-- TODO: Where should DNS run? -->
**Reason:** DNS is critical infrastructure and should be always-on

## Configuration

<!-- TODO: Document key configuration choices -->
- Upstream DNS: <!-- TODO: e.g., Cloudflare 1.1.1.1, Quad9 -->
- Blocklists: <!-- TODO: Which blocklists are enabled -->
- DHCP: <!-- TODO: Handled by DNS server or router? -->

## Availability
Must start before other services depend on DNS resolution.

## Backup
- Configuration exported manually before major changes
<!-- TODO: Automate this -->

## Related Documentation
- [Migration Plan](../procedures/migration-plan.md)
- [Quick Reference](../QUICK-REFERENCE.md)
