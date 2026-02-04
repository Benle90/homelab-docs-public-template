# Nextcloud

**Last Updated:** YYYY-MM-DD
**Status:** <!-- TODO: Active / Planned -->

## Purpose

- File sync
- Calendar (CalDAV)
- Contacts (CardDAV)
- File sharing with external users

## Access

| Method | URL | Use Case |
|--------|-----|----------|
| LAN | `<!-- TODO -->` | Primary - home network |
| VPN | `<!-- TODO -->` | Primary - remote access |
| Tunnel | `<!-- TODO -->` | Occasional - external sharing |

### Client Configuration

- **Desktop/Mobile sync clients:** Use local/VPN IP
- **CalDAV/CardDAV:** Use app passwords only (not main account password)

## Configuration

### trusted_domains

Must include all valid access points:
```php
'trusted_domains' => array (
  0 => '<LOCAL_IP>:<PORT>',     // LAN + VPN
  1 => '<PUBLIC_DOMAIN>',       // Tunnel (if applicable)
),
```

### overwrite Settings

**Do NOT set `overwritehost`** for mixed access - it forces ALL redirects to one host and breaks LAN access.

- Only set `overwrite.cli.url` to control generated links (share URLs, etc.)
- Accept that share links will use one "canonical" URL

## Known Issues

| Issue | Status | Notes |
|-------|--------|-------|
<!-- TODO: Document any known issues -->

## Security

<!-- TODO: Document your security setup -->
- External access protected by <!-- TODO: Cloudflare Access, auth proxy, etc. -->
- App passwords required for sync clients

## Related Documentation
- [Backup Strategy](../recovery/backup-strategy.md)
- [Quick Reference](../QUICK-REFERENCE.md)
- [Lessons Learned](../LESSONS-LEARNED.md)
