# Claude Code Instructions for Homelab Documentation

This file provides context and instructions for Claude Code when working with this repository.

## Setup Mode

> **This section is active on first run.** After setup is complete, it will be replaced with your homelab-specific context.

### Detection

If the file `.setup-complete` does not exist in the repository root, you are in **Setup Mode**. Your first action should be to guide the user through initial configuration of their homelab documentation.

### Behavior in Setup Mode

1. Greet the user and explain this is a homelab documentation template
2. Ask if they want to go through **guided setup** or do it manually
3. If guided: follow the questionnaire below, asking questions in phases
4. After setup: create `.setup-complete` and transform this file

### Setup Questionnaire

Work through these phases one at a time. Ask each phase's questions, wait for answers, then proceed.

**Phase 1: Basics**
1. What is your name or handle? (used for docs and git attribution)
2. What is your GitHub repository name? (e.g., `username/homelab-docs`)

**Phase 2: Network**
3. What is your LAN subnet? (e.g., `192.168.1.0/24`)
4. What is your gateway/router IP?
5. What is your primary DNS setup? (router DNS, Pi-hole, AdGuard, etc.)

**Phase 3: Servers**
6. How many servers do you have? For each one, ask:
   - Hostname
   - IP address
   - Role (infrastructure, storage, general purpose)
   - OS (Proxmox, TrueNAS, Ubuntu, Unraid, etc.)
   - Hardware summary (CPU, RAM, storage) - optional

7. Do you have any VMs or containers? For each:
   - Name/ID
   - IP address
   - Purpose
   - Which server hosts it

**Phase 4: Services**
8. Which services do you run? (ask as a checklist, add any they mention)
   - DNS filtering (AdGuard Home / Pi-hole)
   - Home Assistant
   - Photo management (Immich / PhotoPrism)
   - File sync (Nextcloud / Syncthing)
   - Monitoring (Uptime Kuma / Grafana / Prometheus)
   - Media server (Jellyfin / Plex / Emby)
   - Reverse proxy (Traefik / Nginx Proxy Manager / Caddy)
   - VPN / Remote access (Tailscale / WireGuard)
   - Other: ___

**Phase 5: Smart Home (only if Home Assistant selected)**
9. Do you use Zigbee, Z-Wave, Matter, or Thread?
10. What types of devices do you have? (sensors, lights, plugs, switches, cameras, etc.)
11. How many rooms do you want to document?
12. Do you have voice assistants? (Alexa, Google Home, HomePod)

**Phase 6: Storage & Backup**
13. Do you have a NAS? What type/OS?
14. What is your current backup strategy? (local snapshots, offsite, none)
15. Do you use an offsite backup provider? (Backblaze B2, Storj, AWS S3, none)

### Post-Setup Actions

After gathering all answers, perform these actions:

1. **Populate `docs/current-state.md`** with servers, services, and their locations
2. **Populate `docs/inventory.md`** with hardware details for each server
3. **Populate `docs/QUICK-REFERENCE.md`** with IPs, URLs, and access methods
4. **Populate `docs/network.md`** with subnet, gateway, DNS, and security info
5. **Create/update server docs** in `docs/servers/` for each server
6. **Create service docs** in `docs/services/` for each selected service (copy from `docs/templates/service-template.md`)
7. **Remove unused sections** - e.g., if not using Home Assistant, remove the `docs/services/home-assistant/` directory and its mkdocs.yml nav entries
8. **Update `mkdocs.yml`** navigation to match actual files
9. **Update this file** (CLAUDE.md):
   - Replace the "Setup Mode" section with a "Project Overview" section containing their actual homelab description
   - Fill in the "Network Context" section with real IPs and hostnames
   - Fill in the GitHub Issues section with their repo name
10. **Update `docs/Folder_structure.md`** to reflect actual file tree
11. **Create `.setup-complete`** marker file with the setup date
12. **Commit** all changes with message: `Initial homelab documentation setup`
13. **Remind the user** to search for `<!-- TODO` to find any remaining placeholders

---

## Project Overview

This is a **recovery-grade documentation** repository for a homelab setup. The core philosophy is: "If it's not documented, it doesn't exist. If it's not backed up, it will be lost."

<!-- TODO: Replace this section with your actual homelab description after setup -->
<!-- Example: -->
<!-- **Current state:** All services running on a single server -->
<!-- **Goal state:** Infrastructure services on always-on server, storage on NAS -->

## Before Making Any Changes

1. Read [docs/README.md](docs/README.md) to understand the documentation structure
2. Check [docs/QUICK-REFERENCE.md](docs/QUICK-REFERENCE.md) for current IPs, services, and status
3. Review [docs/current-state.md](docs/current-state.md) to understand what's running NOW vs goal state
4. Check [docs/Folder_structure.md](docs/Folder_structure.md) for where different types of documentation belong
5. **Check [docs/LESSONS-LEARNED.md](docs/LESSONS-LEARNED.md)** for relevant past mistakes on the topic
6. **Check [docs/CHANGELOG.md](docs/CHANGELOG.md)** for recent changes to related files

**When giving advice on risky operations:**
- Reference relevant past lessons from LESSONS-LEARNED.md
- Suggest testing procedures before committing to changes

## After Completing Any Task

**Before saying "done", always check:**

1. **LESSONS-LEARNED.md** - Does this warrant a new entry? (mistakes, discoveries, gotchas)
2. **Documentation** - Are there inconsistencies to fix? (duplicated info, outdated content, missing cross-references)
3. **CHANGELOG.md** - Does it need updating?
4. **Commit and push** - Don't wait to be asked

**Proactively mention improvements** - don't wait for the user to ask.

**When something goes wrong:**
1. Fix the immediate problem
2. **Proactively suggest** adding an entry to LESSONS-LEARNED.md
3. Use the template at [docs/templates/lesson-learned.md](docs/templates/lesson-learned.md)
4. Include: what happened, why it was a problem, how it was fixed, and the lesson learned

## Don't Invent Content

**Always ask before creating:**
- Checklists, verification procedures, or audits
- Success metrics, KPIs, or acceptance criteria
- Progress trackers or status tables (use GitHub Issues instead)
- Templates with fill-in-the-blank sections
- Generic advice sections ("Emergency Contacts", "Tips", etc.)
- Any content the user hasn't explicitly requested

**Document what exists, not what could exist:**
- Only document actual configurations, services, and procedures
- Don't create hypothetical plans or future-state documentation unless asked
- If unsure whether content is needed, ask first

**Progress tracking belongs in GitHub Issues**, not in markdown files.

## Proactive Documentation Improvements

**While working, watch for and suggest fixes for:**

| Issue | Action |
|-------|--------|
| **Duplicated information** | Suggest consolidating to single source of truth, link from other locations |
| **Outdated information** | Flag it, suggest updates or removal |
| **Inconsistent data** | IPs, URLs, service names that don't match across files - suggest corrections |
| **Missing cross-references** | Related docs that should link to each other |
| **Stale "Last Updated" dates** | Files with old dates but recent content changes |
| **Deprecated files** | Files marked deprecated that could be removed or have lingering references |
| **Missing metadata** | Files lacking Purpose, Status, or Last Updated headers |
| **Broken internal links** | Links to moved or renamed files |

**When you notice improvements:**
1. Mention them at the end of completing the user's request
2. Group related suggestions together
3. Offer to implement them if the user agrees
4. Don't interrupt urgent tasks - note improvements for after

## When Making Documentation Changes

### Always Update the Changelog

After any documentation change, update [docs/CHANGELOG.md](docs/CHANGELOG.md) with:
- Date in `YYYY-MM-DD` format
- Change type: `Documentation`, `Configuration`, `Added`, `Removed`, `Monitoring`, `Rationale`
- Brief description with links to related files
- Reference GitHub issues if applicable

### Always Commit and Push Changes

After completing documentation work, always commit and push the changes. Don't wait to be asked.

### Follow Existing Patterns

- **Heading hierarchy:** H1 for page title, H2 for major sections, H3 for subsections
- **Metadata at top of files:** Include `Last Updated`, `Status`, and `Purpose` where appropriate
- **Cross-references:** Link to related documentation using relative markdown links
- **Decision documentation:** Document WHY, not just WHAT

### Status Indicators

Use consistent emoji markers:
- ✅ Working/configured/complete
- ❌ Not working/needed/missing
- ⚠️ Caution/in progress/warning
- 🕐 Time-related information

## File Naming Conventions

- **Regular documentation:** lowercase with hyphens (`backup-strategy.md`, `disaster-recovery.md`)
- **Meta/reference files:** ALL-CAPS (`README.md`, `CHANGELOG.md`, `QUICK-REFERENCE.md`)
- **Directories:** lowercase (`services/`, `recovery/`, `procedures/`)

## Where to Document What

| Content Type | Location |
|-------------|----------|
| **Hardware inventory** | `docs/inventory.md` (single source of truth) |
| Server hardware/config | `docs/servers/` (link to inventory for hardware specs) |
| Server-provided resources (shares, exports) | `docs/servers/` (on the server that provides them) |
| Service documentation | `docs/services/` |
| Backup/recovery procedures | `docs/recovery/` |
| Migration/one-time procedures | `docs/procedures/` |
| Operational quick-lookups (schedules, retention, common commands) | `docs/QUICK-REFERENCE.md` |
| Architecture decisions | `docs/architecture.md` |
| Current running state | `docs/current-state.md` |

### Documentation Placement Principles

**Before adding new information:**
1. Check if an existing file is the natural home (e.g., server config -> server docs)
2. Don't default to QUICK-REFERENCE.md - it's for operational lookups, not detailed configuration

**Single source of truth:**
- Configuration details live in ONE place (usually the most specific location)
- Other files reference it with links, don't duplicate
- Example: NFS share config in `storage-server.md`, backup schedule in `QUICK-REFERENCE.md` references it

**QUICK-REFERENCE.md is for:**
- Frequently-needed operational data (schedules, retention policies, common commands)
- Quick IP/URL lookups for daily use
- NOT for detailed configuration that changes rarely

## Hardware Inventory

**[docs/inventory.md](docs/inventory.md)** is the single source of truth for all physical hardware.

### When Discussing Hardware

**Always check inventory.md first** when the conversation involves:
- Servers, VMs, or compute hardware
- Network equipment (router, switches)
- Smart home devices (hubs, sensors, lights, speakers)
- Any physical device in the homelab

### When Hardware Changes

**Always update inventory.md** when:
- New hardware is added (servers, sensors, smart devices)
- Hardware is replaced or removed
- Device locations change
- New smart home devices are configured
- IP addresses or entity names are discovered

**Then update dependent docs:**
- If adding a server -> also update `docs/servers/` and link to inventory
- If adding smart home device -> also update `docs/services/home-assistant/integrations.md`
- If changing IPs -> also update `docs/QUICK-REFERENCE.md`

### Inventory Structure

The inventory uses anchors (e.g., `{#server1}`, `{#router}`) so other docs can link to specific items:
```markdown
See [My Server](inventory.md#server1) for hardware details.
```

## Network Context

<!-- TODO: Fill in after setup -->
- **Subnet:** <!-- e.g., 192.168.1.0/24 -->
- **Gateway:** <!-- e.g., 192.168.1.1 -->
- **Server 1:** <!-- e.g., 192.168.1.10 -->
- **Server 2:** <!-- e.g., 192.168.1.11 -->

## MkDocs Site

This repository uses MkDocs with Material theme. When adding new pages:
1. Create the markdown file in the appropriate `docs/` subdirectory
2. Update `mkdocs.yml` navigation section to include the new page
3. Test locally with `mkdocs serve` if needed

## When Adding, Renaming, Moving, or Deleting Files

**These files track documentation structure and must stay in sync:**
- `docs/README.md` - Quick navigation links
- `docs/Folder_structure.md` - Complete file tree
- `mkdocs.yml` - Site navigation

### File Change Checklist

| Action | Files to Update |
|--------|-----------------|
| **Create** new .md | `README.md` (if user-facing), `Folder_structure.md`, `mkdocs.yml` |
| **Rename** .md file | Above 3 + search for and fix all links to old filename |
| **Move** .md file | Same as rename |
| **Delete** .md file | Remove from above 3 + search for and remove all links to it |

### How to Check for Broken Links

After renaming, moving, or deleting a file:
```bash
# Search for references to the old filename
grep -r "old-filename.md" docs/
```

## Templates

Reusable templates are available in [docs/templates/](docs/templates/):
- `lesson-learned.md` - For documenting mistakes and discoveries
- `service-template.md` - For documenting a new service

## GitHub Issues Integration

<!-- TODO: Replace with your repo -->
**Repository:** [YOUR_USERNAME/YOUR_REPO](https://github.com/YOUR_USERNAME/YOUR_REPO)

Issues provide persistence across sessions - use them to track work that spans multiple conversations.

### When User Reports a Problem

1. **Immediately check** `gh issue list` for existing related issues
2. **If found:** Show the issue and ask if it's the same problem; update status if needed
3. **If not found:** Ask "Should I create an issue to track this?"
4. **Never create issues without asking** - always get user confirmation first

### When to Check for Existing Issues

| Situation | Action |
|-----------|--------|
| Starting work on a feature/migration | Check for related open issues |
| User mentions something "for later" | Check if issue exists, suggest creating one if not |
| Beginning a new session | Optionally review open issues for context |

### When to Create Issues

**Good candidates for issues:**
- Multi-session projects (migrations, large features)
- Problems discovered but not fixing immediately
- Documentation improvements to do later
- Ideas or enhancements for future consideration
- Bugs or issues that need investigation

**Skip creating issues for:**
- Quick fixes completed in same session
- Trivial changes (typos, small updates)
- Work that's already done

### Issue Workflow

1. **Before starting work:** `gh issue list` - check for related open issues
2. **When creating:** Ask user first, then use `gh issue create`
3. **In commits:** Reference issues with `Fixes #123` or `Relates to #123`
4. **After completing work:** Close issue with summary using `gh issue close`
5. **Discovering future work:** Suggest creating issue to track it

### Issue Labels (if configured)

Use labels to categorize:
- `documentation` - Doc improvements
- `bug` - Something broken
- `enhancement` - New features or improvements
- `migration` - Migration-related tasks
- `infrastructure` - Server/network changes

---

## Meta: Improving These Instructions

**This section tells Claude to evaluate and improve CLAUDE.md itself.**

### When to Evaluate These Instructions

- **At session start:** Briefly check if instructions cover the task at hand
- **After completing work:** Reflect on what was missing or unclear
- **When asking clarifying questions:** Note if a default preference could be documented
- **When user corrects behavior:** Consider if the correction should become a rule

### Signs That Instructions Need Updating

| Observation | Potential Addition |
|-------------|-------------------|
| User repeatedly specifies the same preference | Add as default behavior |
| New service/VM added to homelab | Update Network Context section |
| New convention established during work | Add to relevant conventions section |
| Recurring question about "where does X go?" | Add to "Where to Document What" table |
| New category of mistakes discovered | Add to relevant sections |
| User says "always do X" or "never do Y" | Add as explicit instruction |
| Workflow established that should persist | Document the workflow |

### How to Suggest Instruction Updates

1. **Don't silently update** - always propose changes to the user first
2. **Be specific** - show the exact addition or change
3. **Explain why** - reference the situation that revealed the gap
4. **Group related changes** - batch small updates together
5. **Prioritize** - essential rules > helpful defaults > nice-to-haves
