#!/usr/bin/env python3
"""
Homelab Documentation Setup

Interactive setup wizard that configures your homelab documentation.
No AI subscription needed - just run this script and answer the questions.

Usage:
    python3 setup.py
"""

import os
import re
import sys
import shutil
import datetime
from pathlib import Path

# ============================================================================
# Constants
# ============================================================================

ROOT = Path(__file__).parent.resolve()
DOCS = ROOT / "docs"
TODAY = datetime.date.today().isoformat()

SERVICE_CATALOG = [
    {
        "key": "dns",
        "category": "DNS Filtering",
        "options": ["AdGuard Home", "Pi-hole"],
        "template_files": ["services/dns.md"],
    },
    {
        "key": "homeassistant",
        "category": "Home Assistant",
        "options": ["Home Assistant"],
        "template_files": [],
        "template_dir": "services/home-assistant",
    },
    {
        "key": "photos",
        "category": "Photo Management",
        "options": ["Immich", "PhotoPrism"],
        "template_files": ["services/immich.md"],
    },
    {
        "key": "filesync",
        "category": "File Sync",
        "options": ["Nextcloud", "Syncthing"],
        "template_files": ["services/nextcloud.md"],
    },
    {
        "key": "monitoring",
        "category": "Monitoring",
        "options": ["Uptime Kuma", "Grafana", "Prometheus"],
        "template_files": ["services/monitoring.md"],
    },
    {
        "key": "media",
        "category": "Media Server",
        "options": ["Jellyfin", "Plex", "Emby"],
        "template_files": [],
    },
    {
        "key": "reverseproxy",
        "category": "Reverse Proxy",
        "options": ["Traefik", "Nginx Proxy Manager", "Caddy"],
        "template_files": [],
    },
    {
        "key": "vpn",
        "category": "VPN / Remote Access",
        "options": ["Tailscale", "WireGuard"],
        "template_files": [],
    },
]

# Template files to remove when the corresponding service is NOT selected
TEMPLATE_CLEANUP = {
    "dns": [DOCS / "services" / "dns.md"],
    "homeassistant": [DOCS / "services" / "home-assistant"],
    "photos": [DOCS / "services" / "immich.md"],
    "filesync": [DOCS / "services" / "nextcloud.md"],
    "monitoring": [DOCS / "services" / "monitoring.md"],
}

# ============================================================================
# Terminal UI
# ============================================================================

USE_COLOR = sys.stdout.isatty() and os.environ.get("TERM") != "dumb"


def _c(code, text):
    return f"\033[{code}m{text}\033[0m" if USE_COLOR else text


def bold(t):
    return _c("1", t)


def green(t):
    return _c("32", t)


def yellow(t):
    return _c("33", t)


def cyan(t):
    return _c("36", t)


def dim(t):
    return _c("2", t)


def print_phase(name):
    print()
    print(bold(cyan(f"{'═' * 3} {name} {'═' * 3}")))
    print()


def print_banner():
    print()
    print(bold(cyan("╔══════════════════════════════════════════╗")))
    print(bold(cyan("║   Homelab Documentation Setup Wizard     ║")))
    print(bold(cyan("╚══════════════════════════════════════════╝")))
    print()
    print("  This script will ask about your homelab and populate")
    print("  all documentation files. You can always edit them later.")
    print()
    print(dim("  Press Ctrl+C at any time to abort."))
    print()


# ============================================================================
# Input Helpers
# ============================================================================


def ask(prompt, default="", required=True):
    suffix = f" [{default}]" if default else ""
    while True:
        value = input(f"  {prompt}{suffix}: ").strip()
        if not value and default:
            return default
        if not value and not required:
            return ""
        if not value and required:
            print(yellow("    Required. Please enter a value."))
            continue
        return value


def ask_yn(prompt, default=True):
    hint = "Y/n" if default else "y/N"
    value = input(f"  {prompt} [{hint}]: ").strip().lower()
    if not value:
        return default
    return value in ("y", "yes")


def ask_int(prompt, default=None, min_val=0):
    suffix = f" [{default}]" if default is not None else ""
    while True:
        value = input(f"  {prompt}{suffix}: ").strip()
        if not value and default is not None:
            return default
        try:
            n = int(value)
            if n < min_val:
                print(yellow(f"    Must be at least {min_val}."))
                continue
            return n
        except ValueError:
            print(yellow("    Please enter a number."))


def ask_choice(prompt, options):
    print(f"  {prompt}")
    for i, opt in enumerate(options, 1):
        print(f"    {i}. {opt}")
    while True:
        value = input(f"  Choice [1-{len(options)}]: ").strip()
        try:
            idx = int(value)
            if 1 <= idx <= len(options):
                return options[idx - 1]
        except ValueError:
            pass
        print(yellow(f"    Enter a number between 1 and {len(options)}."))


def ask_multi(prompt, options):
    print(f"  {prompt}")
    for i, opt in enumerate(options, 1):
        print(f"    {i}. {opt}")
    print(dim("  Enter numbers separated by commas, or 'none':"))
    while True:
        value = input("  Selection: ").strip().lower()
        if value in ("none", ""):
            return []
        try:
            indices = [int(x.strip()) for x in value.split(",")]
            if all(1 <= i <= len(options) for i in indices):
                return [options[i - 1] for i in indices]
        except ValueError:
            pass
        print(yellow(f"    Enter numbers between 1 and {len(options)}, comma-separated."))


def slugify(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


# ============================================================================
# Data Collection
# ============================================================================


def collect_config():
    config = {}

    # ── Phase 1: Basics ──────────────────────────────────────────────────
    print_phase("Phase 1: Basics")
    config["name"] = ask("Your name or handle")
    config["github_repo"] = ask(
        "GitHub repository (e.g., username/homelab-docs)"
    )

    # ── Phase 2: Network ─────────────────────────────────────────────────
    print_phase("Phase 2: Network")
    config["subnet"] = ask("LAN subnet", default="192.168.1.0/24")
    config["gateway"] = ask("Gateway/router IP", default="192.168.1.1")
    config["dns_setup"] = ask(
        "Primary DNS setup (e.g., Pi-hole, AdGuard Home, router DNS)"
    )

    # ── Phase 3: Servers ─────────────────────────────────────────────────
    print_phase("Phase 3: Servers")
    num_servers = ask_int("How many servers do you have?", min_val=1)
    config["servers"] = []
    for i in range(num_servers):
        print(f"\n  {bold(f'--- Server {i + 1} ---')}")
        server = {
            "hostname": ask("Hostname"),
            "ip": ask("IP address"),
            "role": ask("Role (infrastructure / storage / general)"),
            "os": ask("OS (Proxmox / TrueNAS / Ubuntu / Unraid / etc.)"),
            "hardware": ask(
                "Hardware summary (CPU, RAM, storage) - optional",
                required=False,
            ),
        }
        config["servers"].append(server)

    print()
    config["vms"] = []
    if ask_yn("Do you have VMs or containers to document?"):
        num_vms = ask_int("How many?", min_val=1)
        for i in range(num_vms):
            print(f"\n  {bold(f'--- VM/Container {i + 1} ---')}")
            vm = {
                "name": ask("Name or ID"),
                "ip": ask("IP address"),
                "purpose": ask("Purpose"),
                "host": ask(
                    "Host server (hostname of the server that runs it)"
                ),
            }
            config["vms"].append(vm)

    # ── Phase 4: Services ────────────────────────────────────────────────
    print_phase("Phase 4: Services")
    categories = [s["category"] for s in SERVICE_CATALOG]
    selected_cats = ask_multi("Which services do you run?", categories)

    config["services"] = []
    for cat in selected_cats:
        entry = next(s for s in SERVICE_CATALOG if s["category"] == cat)
        if len(entry["options"]) == 1:
            product = entry["options"][0]
        else:
            product = ask_choice(f"Which {cat} product?", entry["options"])
        config["services"].append(
            {"key": entry["key"], "category": cat, "product": product}
        )

    print()
    if ask_yn("Any other services not listed above?", default=False):
        while True:
            name = ask(
                "Service name (or press Enter when done)", required=False
            )
            if not name:
                break
            config["services"].append(
                {"key": slugify(name), "category": name, "product": name}
            )

    # ── Phase 5: Smart Home (if Home Assistant selected) ─────────────────
    has_ha = any(s["key"] == "homeassistant" for s in config["services"])
    config["smart_home"] = None
    if has_ha:
        print_phase("Phase 5: Smart Home")
        protocols = ask_multi(
            "Which protocols do you use?",
            ["Zigbee", "Z-Wave", "Matter", "Thread", "Wi-Fi", "Bluetooth"],
        )
        device_types = ask_multi(
            "What device types do you have?",
            [
                "Sensors",
                "Lights",
                "Plugs/Switches",
                "Cameras",
                "Locks",
                "Speakers",
                "Covers/Blinds",
            ],
        )
        rooms = ask_int("How many rooms to document?", default=0, min_val=0)
        voice = ask_multi(
            "Voice assistants?",
            ["Alexa", "Google Home", "HomePod"],
        )
        config["smart_home"] = {
            "protocols": protocols,
            "device_types": device_types,
            "rooms": rooms,
            "voice_assistants": voice,
        }

    # ── Phase 6: Storage & Backup ────────────────────────────────────────
    print_phase("Phase 6: Storage & Backup")
    config["has_nas"] = ask_yn(
        "Do you have a dedicated NAS?", default=False
    )
    config["nas_type"] = ""
    if config["has_nas"]:
        config["nas_type"] = ask(
            "NAS type/OS (TrueNAS, Synology, QNAP, etc.)"
        )
    config["backup_strategy"] = ask(
        "Current backup strategy",
        default="Not yet configured",
        required=False,
    )
    config["offsite_provider"] = ask(
        "Offsite backup provider (Backblaze B2 / Storj / AWS S3 / none)",
        default="None",
        required=False,
    )

    return config


# ============================================================================
# Summary
# ============================================================================


def print_summary(config):
    print()
    print(bold(cyan("═══ Summary ═══")))
    print()
    print(f"  Name:      {config['name']}")
    print(f"  GitHub:    {config['github_repo']}")
    print(f"  Subnet:    {config['subnet']}")
    print(f"  Gateway:   {config['gateway']}")
    print(f"  DNS:       {config['dns_setup']}")
    print()
    print(f"  Servers ({len(config['servers'])}):")
    for s in config["servers"]:
        hw = f" - {s['hardware']}" if s["hardware"] else ""
        print(f"    {s['hostname']} ({s['ip']}) - {s['role']} - {s['os']}{hw}")
    if config["vms"]:
        print(f"\n  VMs/Containers ({len(config['vms'])}):")
        for v in config["vms"]:
            print(f"    {v['name']} ({v['ip']}) on {v['host']}")
    if config["services"]:
        print(f"\n  Services ({len(config['services'])}):")
        for svc in config["services"]:
            print(f"    {svc['product']}")
    if config["smart_home"]:
        sh = config["smart_home"]
        if sh["protocols"]:
            print(f"\n  Smart Home Protocols: {', '.join(sh['protocols'])}")
        if sh["device_types"]:
            print(f"  Device Types: {', '.join(sh['device_types'])}")
    print(f"\n  Backup: {config['backup_strategy']}")
    offsite = config.get("offsite_provider", "None")
    if offsite and offsite.lower() != "none":
        print(f"  Offsite:   {offsite}")
    print()


# ============================================================================
# File Generators
# ============================================================================


def gen_current_state(config):
    lines = [
        f"# Current State Documentation",
        f"",
        f"**Last Updated:** {TODAY}",
        f"**Status:** Operational",
        f"",
        f"This document describes what is **actually running today**.",
        f"",
        f"---",
        f"",
        f"## Infrastructure Overview",
        f"",
    ]

    for i, server in enumerate(config["servers"]):
        anchor = slugify(server["hostname"])
        lines += [
            f"### Server {i + 1}: {server['hostname']} {{#{anchor}}}",
            f"**Status:** Operational",
            f"",
            f"**Hostname:** `{server['hostname']}`",
            f"**IP Address:** {server['ip']}",
            f"",
            f"**Hardware:** See [inventory.md](inventory.md#{anchor}) for full specs",
            f"**OS:** {server['os']}",
            f"",
        ]
        server_vms = [
            v
            for v in config["vms"]
            if v["host"].lower() == server["hostname"].lower()
        ]
        if server_vms:
            lines.append("**VMs/Containers:**")
            for vm in server_vms:
                lines.append(
                    f"- **{vm['name']}** ({vm['ip']}) - {vm['purpose']}"
                )
            lines.append("")

        lines += [
            "**Services Currently Running:**",
            "<!-- TODO: List services running on this server with URLs -->",
            "",
            "---",
            "",
        ]

    lines += [
        "## Network Configuration",
        "",
        f"**LAN:** {config['subnet']}",
        f"**Gateway:** {config['gateway']}",
        "",
        "**Server IP Addresses:**",
    ]
    for s in config["servers"]:
        lines.append(f"- {s['hostname']}: {s['ip']}")
    for vm in config["vms"]:
        lines.append(f"- {vm['name']}: {vm['ip']} (VM on {vm['host']})")
    lines += [
        "",
        f"**DNS Setup:** {config['dns_setup']}",
        "",
        "---",
        "",
        "## Backup Status",
        "",
        f"**Strategy:** {config['backup_strategy']}",
    ]
    offsite = config.get("offsite_provider", "None")
    if offsite and offsite.lower() != "none":
        lines.append(f"**Offsite:** {offsite}")
    lines.append("")

    for s in config["servers"]:
        lines += [
            f"### {s['hostname']}",
            "- **Status:** <!-- TODO: Configured / Not configured -->",
            "- **Method:** <!-- TODO -->",
            "- **Schedule:** <!-- TODO -->",
            "- **Tested:** <!-- TODO: Yes / No -->",
            "",
        ]

    lines += [
        "---",
        "",
        "## Notes",
        "",
        "- Philosophy: If not documented, it doesn't exist",
        "- Priority: Don't break daily-use services",
        "",
    ]
    return "\n".join(lines)


def gen_inventory(config):
    lines = [
        "# Hardware Inventory",
        "",
        f"**Last Updated:** {TODAY}",
        "",
        "**Purpose:** Single source of truth for all physical hardware in the homelab.",
        "Other documentation should reference this file rather than duplicating hardware details.",
        "",
        "**Linking:** This file uses anchors so other docs can link to specific items:",
        "```markdown",
        "See [My Server](inventory.md#server-hostname) for hardware details.",
        "```",
        "",
        "---",
        "",
        "## Servers",
        "",
    ]

    for server in config["servers"]:
        anchor = slugify(server["hostname"])
        lines += [
            f"### {server['hostname']} {{#{anchor}}}",
            "",
            "| Attribute | Value |",
            "|-----------|-------|",
            f"| **Hostname** | `{server['hostname']}` |",
            f"| **IP Address** | {server['ip']} |",
            f"| **Role** | {server['role']} |",
            f"| **OS** | {server['os']} |",
            "",
        ]
        if server["hardware"]:
            lines += [f"**Hardware:** {server['hardware']}", ""]
        else:
            lines += [
                "**Hardware:**",
                "",
                "| Component | Model |",
                "|-----------|-------|",
                "| Type | <!-- TODO --> |",
                "| CPU | <!-- TODO --> |",
                "| RAM | <!-- TODO --> |",
                "| Storage | <!-- TODO --> |",
                "",
            ]
        lines += [
            f"**Documentation:** [Server Docs](servers/{slugify(server['hostname'])}.md)",
            "",
            "---",
            "",
        ]

    # Network equipment
    lines += [
        "## Network Equipment",
        "",
        "### Router {#router}",
        "",
        "| Attribute | Value |",
        "|-----------|-------|",
        "| **Model** | <!-- TODO --> |",
        f"| **IP Address** | {config['gateway']} |",
        "| **Role** | Gateway, DHCP, fallback DNS |",
        "",
        "---",
        "",
    ]

    # Smart home devices
    if config.get("smart_home"):
        sh = config["smart_home"]
        lines += ["## Smart Home Devices", ""]
        if sh["protocols"]:
            lines.append(f"**Protocols:** {', '.join(sh['protocols'])}")
            lines.append("")
        if sh["device_types"]:
            lines += [
                "| Device Type | Count | Notes |",
                "|-------------|-------|-------|",
            ]
            for dt in sh["device_types"]:
                lines.append(f"| {dt} | <!-- TODO --> | <!-- TODO --> |")
            lines.append("")
        lines += ["---", ""]

    # Related docs
    lines += ["## Related Documentation", ""]
    lines.append("- [Quick Reference](QUICK-REFERENCE.md) - IP addresses and URLs")
    for s in config["servers"]:
        slug = slugify(s["hostname"])
        lines.append(f"- [{s['hostname']}](servers/{slug}.md)")
    lines.append("")
    return "\n".join(lines)


def gen_quick_reference_top(config):
    lines = [
        "# Quick Reference Guide",
        "",
        f"**Last Updated:** {TODAY}",
        "",
        "Quick access to frequently needed information. Keep this file updated as things change.",
        "",
        "---",
        "",
        "## Network Information",
        "",
        "### LAN Configuration",
        f"- **Subnet:** {config['subnet']}",
        f"- **Gateway:** {config['gateway']}",
        f"- **DNS Primary:** {config['dns_setup']}",
        "- **DNS Secondary:** <!-- TODO: fallback DNS -->",
        "",
        "### IP Addresses",
        "",
        "| Device/Service | IP Address | Notes |",
        "|----------------|------------|-------|",
        f"| Router/Gateway | {config['gateway']} | |",
    ]
    for s in config["servers"]:
        lines.append(f"| {s['hostname']} | {s['ip']} | {s['role']} |")
    for vm in config["vms"]:
        lines.append(f"| {vm['name']} | {vm['ip']} | {vm['purpose']} |")
    lines += [
        "",
        "---",
        "",
        "## Access Methods",
        "",
        "### Web Interfaces",
        "",
        "| Service | URL | Notes |",
        "|---------|-----|-------|",
    ]
    for svc in config["services"]:
        lines.append(f"| {svc['product']} | <!-- TODO: http://IP:PORT/ --> | |")
    lines += [
        "",
        "### Remote Access",
        "",
    ]
    vpn = next((s for s in config["services"] if s["key"] == "vpn"), None)
    rp = next(
        (s for s in config["services"] if s["key"] == "reverseproxy"), None
    )
    if vpn:
        lines.append(f"- **{vpn['product']}:** <!-- TODO: describe setup -->")
    if rp:
        lines.append(
            f"- **{rp['product']}:** <!-- TODO: describe setup -->"
        )
    if not vpn and not rp:
        lines.append("- <!-- TODO: describe remote access setup -->")
    lines += [
        "",
        "**Security Rules:**",
        "- No port forwarding on router",
        "- No public SSH access",
        "- Admin access only via VPN",
        "<!-- TODO: Adjust to match your security posture -->",
        "",
        "---",
        "",
        "## Hardware Quick Reference",
        "",
        "> Full specs: [Hardware Inventory](inventory.md) (single source of truth)",
        "",
    ]
    for s in config["servers"]:
        lines += [
            f"### {s['hostname']}",
            f"- **Role:** {s['role']}",
            f"- **OS:** {s['os']}",
            f"- **IP:** {s['ip']}",
            "",
        ]
    lines += [
        "---",
        "",
        "## Critical Services",
        "",
        "| Service | Priority | Daily Use? |",
        "|---------|----------|------------|",
    ]
    for svc in config["services"]:
        lines.append(
            f"| {svc['product']} | <!-- TODO --> | <!-- TODO --> |"
        )
    lines += [
        "",
        "---",
        "",
        "## Backup Locations",
        "",
        f"**Strategy:** {config['backup_strategy']}",
    ]
    offsite = config.get("offsite_provider", "None")
    if offsite and offsite.lower() != "none":
        lines.append(f"**Offsite:** {offsite}")
    lines += [
        "",
        "<!-- TODO: Fill in backup schedule and retention details -->",
        "",
        "---",
        "",
    ]
    return "\n".join(lines)


def gen_network(config):
    lines = [
        "# Network Configuration",
        "",
        f"**Last Updated:** {TODAY}",
        "**Status:** Current",
        "",
        "## LAN",
        f"Subnet: {config['subnet']}",
        f"Gateway: {config['gateway']}",
        "",
        "## DNS",
        f"Primary: {config['dns_setup']}",
        "Secondary: <!-- TODO: fallback DNS -->",
        "",
        "## Remote Access",
    ]
    vpn = next((s for s in config["services"] if s["key"] == "vpn"), None)
    rp = next(
        (s for s in config["services"] if s["key"] == "reverseproxy"), None
    )
    if vpn:
        lines.append(f"- {vpn['product']}: <!-- TODO: describe setup -->")
    if rp:
        lines.append(f"- {rp['product']}: <!-- TODO: describe setup -->")
    if not vpn and not rp:
        lines.append("- <!-- TODO: describe remote access setup -->")
    lines += [
        "",
        "## Security Rules",
        "- No port forwarding",
        "- No public SSH",
        "- Admin access only via VPN",
        "<!-- TODO: Adjust to your security posture -->",
        "",
        "## Firewall Rules",
        "",
        "<!-- TODO: Document your firewall configuration -->",
        "",
    ]
    return "\n".join(lines)


def gen_server_doc(server, vms):
    anchor = slugify(server["hostname"])
    is_storage = "storage" in server["role"].lower()

    lines = [
        f"# {server['hostname']}",
        "",
        f"> Hardware specs: [inventory.md](../inventory.md#{anchor})",
        "",
        f"**Hostname:** `{server['hostname']}`",
        f"**IP Address:** {server['ip']}",
        "",
        "## OS",
        server["os"],
        "",
        "## Role",
        server["role"],
        "",
        "## Responsibilities",
        "<!-- TODO: List what this server is responsible for -->",
        "",
    ]

    server_vms = [
        v for v in vms if v["host"].lower() == server["hostname"].lower()
    ]
    lines.append("## Current VMs/Containers")
    lines.append("")
    if server_vms:
        for vm in server_vms:
            lines += [
                f"### {vm['name']}",
                f"- **IP Address:** {vm['ip']}",
                f"- **Purpose:** {vm['purpose']}",
                "",
                "**Services:**",
                "<!-- TODO: List services running in this VM -->",
                "",
            ]
    else:
        lines += [
            "<!-- TODO: Add VMs/containers running on this server -->",
            "",
        ]

    if is_storage:
        lines += [
            "## Storage Layout",
            "<!-- TODO: Describe your storage layout (drives, RAID/ZFS, etc.) -->",
            "",
            "## Network Shares",
            "",
            "### NFS Shares",
            "",
            "| Name | Path | Purpose | Allowed Hosts |",
            "|------|------|---------|---------------|",
            "<!-- TODO: Add NFS shares -->",
            "",
            "### SMB Shares",
            "",
            "| Name | Path | Purpose |",
            "|------|------|---------|",
            "<!-- TODO: Add SMB shares -->",
            "",
        ]

    lines += [
        "## Design Principle",
    ]
    if is_storage:
        lines += [
            "- All critical infrastructure should NOT depend on this server",
            "- This server can be shut down without breaking core network services",
        ]
    else:
        lines += [
            "- No critical data stored locally",
            "- Server must be rebuildable from backups",
        ]
    lines += [
        "<!-- TODO: Adjust to your design philosophy -->",
        "",
    ]
    return "\n".join(lines)


def gen_service_doc(service):
    lines = [
        f"# {service['product']}",
        "",
        f"**Last Updated:** {TODAY}",
        "**Status:** Active",
        "",
        "## Purpose",
        f"<!-- TODO: What does {service['product']} do in your setup? -->",
        "",
        "## Current Location",
        "**Running on:** <!-- TODO: Server name (IP) -->",
        "**URL:** <!-- TODO: http://IP:PORT/ -->",
        "",
        "## Access",
        "",
        "| Method | URL | Use Case |",
        "|--------|-----|----------|",
        "| LAN | <!-- TODO --> | Primary |",
        "| VPN | <!-- TODO --> | Remote |",
        "",
        "## Configuration",
        "<!-- TODO: Key configuration details -->",
        "",
        "## Data",
        "<!-- TODO: Where does this service store its data? -->",
        "",
        "## Backup",
        "<!-- TODO: How is this service backed up? -->",
        "",
        "## Related Documentation",
        "- [Backup Strategy](../recovery/backup-strategy.md)",
        "- [Quick Reference](../QUICK-REFERENCE.md)",
        "",
    ]
    return "\n".join(lines)


def gen_services_overview(config):
    lines = [
        "# Services Overview",
        "",
        "This section documents all services running in the homelab.",
        "",
    ]
    for svc in config["services"]:
        slug = slugify(svc["product"])
        if svc["key"] == "homeassistant":
            link = "services/home-assistant/home_assistant.md"
        else:
            link = f"services/{slug}.md"
        lines += [
            f"### [{svc['product']}]({link})",
            f"**Category:** {svc['category']}",
            "**Status:** Active",
            "**Location:** <!-- TODO: server name -->",
            "",
            "---",
            "",
        ]

    lines += [
        "## Service Status Legend",
        "",
        "- **Active**: Running and actively used",
        "- **Planned**: Not yet deployed",
        "- **Maintenance**: Temporarily offline",
        "",
        "---",
        "",
        f"**Last Updated**: {TODAY}",
        "",
    ]
    return "\n".join(lines)


def gen_architecture(config):
    lines = [
        "# Architecture Overview",
        "",
        f"**Last Updated:** {TODAY}",
        "**Status:** Goal state",
        "",
        "## Design Goals",
        "- Separation of infrastructure and data",
        "- Minimal power usage",
        "- No inbound ports exposed",
        "- Secure remote access",
        "- Easy recovery and migration",
        "<!-- TODO: Adjust these goals to match your priorities -->",
        "",
        "## Server Roles",
        "",
    ]
    for server in config["servers"]:
        lines += [
            f"### {server['hostname']} ({server['role'].title()})",
            f"- **OS:** {server['os']}",
        ]
        server_vms = [
            v
            for v in config["vms"]
            if v["host"].lower() == server["hostname"].lower()
        ]
        for vm in server_vms:
            lines.append(f"- {vm['name']} - {vm['purpose']}")
        lines += [
            "<!-- TODO: List responsibilities -->",
            "",
        ]

    lines += [
        "## Current vs Goal State",
        "",
        "See [current-state.md](current-state.md) for what is actually running today.",
        "",
    ]
    return "\n".join(lines)


def gen_readme(config):
    lines = [
        "# Homelab Documentation",
        "",
        f"**Owner:** {config['name']}",
        "**Purpose:** Recovery, rebuild, long-term maintainability",
        "",
        "This repository documents the entire homelab setup with the assumption that",
        "**everything may need to be rebuilt from scratch**.",
        "",
        "> If it's not documented, it doesn't exist. If it's not backed up, it will be lost.",
        "",
        "---",
        "",
        "## Quick Navigation",
        "",
        "### Current State & Planning",
        "- [Current State](current-state.md) - What's deployed right now",
        "- [Quick Reference](QUICK-REFERENCE.md) - IPs, URLs, key commands",
        "- [Hardware Inventory](inventory.md) - All physical hardware",
        "- [Architecture](architecture.md) - Design goals and server roles",
        "- [Changelog](CHANGELOG.md) - All significant changes and decisions",
        "- [Lessons Learned](LESSONS-LEARNED.md) - What worked, what didn't",
        "",
        "### Servers",
    ]
    for s in config["servers"]:
        slug = slugify(s["hostname"])
        lines.append(f"- [{s['hostname']}](servers/{slug}.md) - {s['role']}")
    lines += [
        "",
        "### Network",
        "- [Network Architecture](network.md) - Topology, firewall, routing",
        "",
        "### Services",
        "- **[Services Overview](services.md)** - All running services",
    ]
    for svc in config["services"]:
        slug = slugify(svc["product"])
        if svc["key"] == "homeassistant":
            lines.append(
                f"- [{svc['product']}](services/home-assistant/home_assistant.md)"
            )
        else:
            lines.append(f"- [{svc['product']}](services/{slug}.md)")
    lines += [
        "",
        "### Recovery",
        "- [Recovery Overview](recovery/backups.md)",
        "- [Backup Strategy](recovery/backup-strategy.md)",
        "- [Disaster Recovery](recovery/disaster-recovery.md)",
        "",
        "---",
        "",
        "## Documentation Goals",
        "",
        "- **Recovery-grade**: Sufficient to rebuild everything from scratch",
        "- **Single source of truth**: Each piece of information lives in one place",
        "- **Decision tracking**: Document WHY, not just WHAT",
        "- **Living document**: Updated as your homelab evolves",
        "- **Version controlled**: All changes tracked in git",
        "",
    ]
    return "\n".join(lines)


def gen_mkdocs_yml(config):
    lines = [
        "site_name: Homelab Documentation",
        "site_description: Personal homelab setup and procedures",
        f"site_author: {config['name']}",
        "",
        "theme:",
        "  name: material",
        "  palette:",
        "    primary: indigo",
        "    accent: indigo",
        "  features:",
        "    - navigation.tabs",
        "    - navigation.sections",
        "    - toc.integrate",
        "    - search.suggest",
        "",
        "nav:",
        "  - Home: README.md",
        "  - Current State: current-state.md",
        "  - Quick Reference: QUICK-REFERENCE.md",
        "  - Hardware Inventory: inventory.md",
        "  - Servers:",
    ]
    for s in config["servers"]:
        slug = slugify(s["hostname"])
        lines.append(f"    - \"{s['hostname']}\": servers/{slug}.md")
    lines += [
        "  - Network: network.md",
        "  - Services:",
        "    - Overview: services.md",
    ]
    for svc in config["services"]:
        slug = slugify(svc["product"])
        if svc["key"] == "homeassistant":
            lines += [
                "    - Home Assistant:",
                "      - Overview: services/home-assistant/home_assistant.md",
                "      - Automations: services/home-assistant/ha_automations.md",
                "      - Scripts: services/home-assistant/scripts.md",
                "      - Integrations: services/home-assistant/integrations.md",
                "      - Dashboards: services/home-assistant/dashboards.md",
                "      - Config Files: services/home-assistant/configs/README.md",
            ]
        else:
            lines.append(
                f"    - \"{svc['product']}\": services/{slug}.md"
            )
    lines += [
        "  - Procedures:",
        "    - Migration Plan: procedures/migration-plan.md",
        "  - Recovery:",
        "    - Overview: recovery/backups.md",
        "    - Backup Strategy: recovery/backup-strategy.md",
        "    - Disaster Recovery: recovery/disaster-recovery.md",
        "  - Changelog: CHANGELOG.md",
        "  - Lessons Learned: LESSONS-LEARNED.md",
        "",
        "markdown_extensions:",
        "  - admonition",
        "  - codehilite",
        "  - toc:",
        "      permalink: true",
        "",
    ]
    return "\n".join(lines)


def gen_folder_structure(config):
    lines = [
        "# Documentation Folder Structure",
        "",
        f"**Last Updated:** {TODAY}",
        "",
        "---",
        "",
        "## Current Structure",
        "",
        "```",
        "docs/",
        "├── README.md",
        "├── CHANGELOG.md",
        "├── QUICK-REFERENCE.md",
        "├── LESSONS-LEARNED.md",
        "├── Folder_structure.md",
        "├── current-state.md",
        "├── architecture.md",
        "├── network.md",
        "├── inventory.md",
        "├── services.md",
        "│",
        "├── servers/",
    ]
    server_slugs = [slugify(s["hostname"]) for s in config["servers"]]
    for i, slug in enumerate(server_slugs):
        prefix = "│   └──" if i == len(server_slugs) - 1 else "│   ├──"
        lines.append(f"{prefix} {slug}.md")

    lines += ["│", "├── services/"]

    service_files = []
    has_ha = False
    for svc in config["services"]:
        if svc["key"] == "homeassistant":
            has_ha = True
        else:
            service_files.append(f"{slugify(svc['product'])}.md")

    for i, f in enumerate(service_files):
        if not has_ha and i == len(service_files) - 1:
            lines.append(f"│   └── {f}")
        else:
            lines.append(f"│   ├── {f}")

    if has_ha:
        lines += [
            "│   └── home-assistant/",
            "│       ├── home_assistant.md",
            "│       ├── ha_automations.md",
            "│       ├── integrations.md",
            "│       ├── dashboards.md",
            "│       ├── scripts.md",
            "│       └── configs/",
            "│           └── README.md",
        ]

    lines += [
        "│",
        "├── recovery/",
        "│   ├── backups.md",
        "│   ├── backup-strategy.md",
        "│   ├── disaster-recovery.md",
        "│   ├── proxmox-backup-restore.md",
        "│   └── truenas-backup-restore.md",
        "│",
        "├── procedures/",
        "│   └── migration-plan.md",
        "│",
        "├── projects/",
        "│   └── homelab-proxmox.md",
        "│",
        "└── templates/",
        "    ├── lesson-learned.md",
        "    └── service-template.md",
        "```",
        "",
    ]
    return "\n".join(lines)


def gen_changelog_entry(config):
    servers_list = ", ".join(s["hostname"] for s in config["servers"])
    services_list = ", ".join(s["product"] for s in config["services"])
    return (
        f"## {TODAY}\n"
        f"\n"
        f"### Added\n"
        f"- Initial homelab documentation setup via interactive wizard\n"
        f"- Servers: {servers_list}\n"
        f"- Services: {services_list}\n"
    )


# ============================================================================
# File Operations
# ============================================================================


def write_file(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content)
    rel = path.relative_to(ROOT)
    print(f"  {green('✓')} {rel}")


def remove_path(path):
    if not path.exists():
        return
    rel = path.relative_to(ROOT)
    if path.is_dir():
        shutil.rmtree(path)
    else:
        path.unlink()
    print(f"  {dim('✗')} {rel} (removed)")


def cleanup_template_server_docs():
    """Remove the template server doc files."""
    for name in ["infra-server.md", "storage-server.md"]:
        remove_path(DOCS / "servers" / name)


def cleanup_unused_services(config):
    """Remove template files for services that were not selected."""
    selected_keys = {s["key"] for s in config["services"]}

    for key, paths in TEMPLATE_CLEANUP.items():
        if key not in selected_keys:
            for path in paths:
                remove_path(path)

    # Remove template files when the chosen product has a different slug
    # e.g., dns.md removed when AdGuard Home chosen (creates adguard-home.md instead)
    template_file_names = {
        "dns": "dns",
        "photos": "immich",
        "filesync": "nextcloud",
        "monitoring": "monitoring",
    }
    for svc in config["services"]:
        template_name = template_file_names.get(svc["key"])
        if template_name and slugify(svc["product"]) != template_name:
            remove_path(DOCS / "services" / f"{template_name}.md")


def update_quick_reference(config):
    """Update QUICK-REFERENCE.md: regenerate top, keep command reference."""
    qr_path = DOCS / "QUICK-REFERENCE.md"
    static_bottom = ""

    if qr_path.is_file():
        existing = qr_path.read_text()
        marker = "## Common Commands"
        idx = existing.find(marker)
        if idx != -1:
            static_bottom = existing[idx:]

    dynamic_top = gen_quick_reference_top(config)
    write_file(qr_path, dynamic_top + static_bottom)


def update_changelog(config):
    """Prepend a setup entry to CHANGELOG.md."""
    path = DOCS / "CHANGELOG.md"
    entry = gen_changelog_entry(config)

    if path.is_file():
        existing = path.read_text()
        # Insert after the header and instructions, before the template entry
        marker = "---\n\n## YYYY-MM-DD"
        idx = existing.find(marker)
        if idx != -1:
            new_content = existing[: idx + 4] + "\n" + entry + "\n" + existing[idx + 4 :]
        else:
            # Fallback: prepend after first ---
            first_sep = existing.find("---\n")
            if first_sep != -1:
                pos = first_sep + 4
                new_content = existing[:pos] + "\n" + entry + "\n" + existing[pos:]
            else:
                new_content = entry + "\n" + existing
    else:
        new_content = "# Homelab Changelog\n\n---\n\n" + entry

    write_file(path, new_content)


def update_claude_md(config):
    """Update CLAUDE.md: remove setup wizard, fill in real data."""
    path = ROOT / "CLAUDE.md"
    if not path.is_file():
        return

    content = path.read_text()

    # 1. Remove the Setup Mode section
    #    It starts with "## Setup Mode" and ends at the "---" before "## Project Overview"
    setup_pattern = re.compile(
        r"## Setup Mode\n.*?\n---\n\n(?=## Project Overview)",
        re.DOTALL,
    )
    content = setup_pattern.sub("", content)

    # 2. Replace Project Overview content
    servers_desc = ", ".join(
        f"{s['hostname']} ({s['ip']})" for s in config["servers"]
    )
    services_desc = ", ".join(s["product"] for s in config["services"])
    new_overview = (
        f"## Project Overview\n\n"
        f"This is a **recovery-grade documentation** repository for {config['name']}'s homelab setup. "
        f'The core philosophy is: "If it\'s not documented, it doesn\'t exist. '
        f"If it's not backed up, it will be lost.\"\n\n"
        f"**Servers:** {servers_desc}\n"
        f"**Services:** {services_desc}\n\n"
    )
    overview_pattern = re.compile(
        r"## Project Overview\n.*?(?=## Before Making Any Changes)",
        re.DOTALL,
    )
    content = overview_pattern.sub(new_overview, content)

    # 3. Update Network Context
    net_lines = [
        "## Network Context\n",
        f"- **Subnet:** {config['subnet']}",
        f"- **Gateway:** {config['gateway']}",
    ]
    for s in config["servers"]:
        net_lines.append(f"- **{s['hostname']}:** {s['ip']}")
    net_lines.append("")
    new_net = "\n".join(net_lines) + "\n"
    net_pattern = re.compile(
        r"## Network Context\n.*?(?=\n## )", re.DOTALL
    )
    content = net_pattern.sub(new_net, content)

    # 4. Update GitHub repo
    content = content.replace("YOUR_USERNAME/YOUR_REPO", config["github_repo"])

    write_file(path, content)


# ============================================================================
# Main
# ============================================================================


def populate_all(config):
    print()
    print(bold("Writing files..."))
    print()

    # Cleanup first
    cleanup_template_server_docs()
    cleanup_unused_services(config)

    # Core docs
    write_file(DOCS / "current-state.md", gen_current_state(config))
    write_file(DOCS / "inventory.md", gen_inventory(config))
    write_file(DOCS / "network.md", gen_network(config))
    write_file(DOCS / "services.md", gen_services_overview(config))
    write_file(DOCS / "architecture.md", gen_architecture(config))
    write_file(DOCS / "README.md", gen_readme(config))
    write_file(DOCS / "Folder_structure.md", gen_folder_structure(config))

    # Hybrid update: keep command reference in QUICK-REFERENCE.md
    update_quick_reference(config)

    # Server docs (one per server)
    for server in config["servers"]:
        slug = slugify(server["hostname"])
        path = DOCS / "servers" / f"{slug}.md"
        write_file(path, gen_server_doc(server, config["vms"]))

    # Service docs (skip Home Assistant - it keeps its existing directory)
    for svc in config["services"]:
        if svc["key"] == "homeassistant":
            continue
        slug = slugify(svc["product"])
        path = DOCS / "services" / f"{slug}.md"
        write_file(path, gen_service_doc(svc))

    # Config files
    write_file(ROOT / "mkdocs.yml", gen_mkdocs_yml(config))

    # Update existing files
    update_changelog(config)
    update_claude_md(config)

    # Marker file
    write_file(ROOT / ".setup-complete", f"Setup completed on {TODAY}\n")


def main():
    try:
        print_banner()

        # Check if already set up
        if (ROOT / ".setup-complete").is_file():
            print(yellow("  Setup has already been completed."))
            if not ask_yn(
                "Run setup again? This will overwrite existing files.",
                default=False,
            ):
                sys.exit(0)
            print()

        # Collect answers
        config = collect_config()

        # Show summary
        print_summary(config)

        if not ask_yn("Proceed with setup?"):
            print("\n  Aborted.")
            sys.exit(0)

        # Write everything
        populate_all(config)

        # Done
        print()
        print(bold(green("  Setup complete!")))
        print()
        print(f"  Next steps:")
        print(f"    1. Search for {cyan('<!-- TODO')} to find remaining placeholders")
        print(f"    2. Preview your docs: {cyan('pip install -r requirements.txt && mkdocs serve')}")
        print(f"    3. Commit your changes: {cyan('git add -A && git commit -m \"Initial homelab documentation setup\"')}")
        print()

    except KeyboardInterrupt:
        print("\n\n  Aborted.")
        sys.exit(1)


if __name__ == "__main__":
    main()
