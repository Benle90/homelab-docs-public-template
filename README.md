# Homelab Documentation Template

A recovery-grade documentation template for your homelab, designed to be used with [Claude Code](https://claude.ai/claude-code) for AI-assisted setup and maintenance.

> "If it's not documented, it doesn't exist. If it's not backed up, it will be lost."

## Features

- **MkDocs Material** theme with full navigation and search
- **Structured templates** for servers, services, and recovery procedures
- **Claude Code integration** with guided setup wizard (asks you questions and fills in the docs)
- **Hardware inventory** with cross-referencing anchors
- **Backup strategy** and disaster recovery planning
- **Lessons learned** knowledge base
- **Single source of truth** patterns to avoid duplicate information
- **Home Assistant module** (optional) with automation, integration, and dashboard docs

## Quick Start

### Option 1: Interactive Setup Script (Recommended)

1. Use this template to create your own repository
2. Clone it locally
3. Run the setup wizard:
   ```bash
   python3 setup.py
   ```
4. Answer the questions about your homelab (servers, services, network)
5. The script populates all template files, removes unused sections, and updates navigation
6. Search for `<!-- TODO` to fill in any remaining details

No AI subscription or external services needed - just Python 3.7+.

### Option 2: With Claude Code

1. Use this template to create your own repository
2. Clone it locally
3. Open the repo in your terminal
4. Run [Claude Code](https://claude.ai/claude-code) - it will detect this is a fresh setup and walk you through a guided questionnaire
5. Claude will populate all template files with your homelab's information

### Option 3: Manual Setup

1. Use this template to create your own repository
2. Clone it locally
3. Search for `<!-- TODO` to find all placeholders
4. Start filling in files in this order:
   - `docs/current-state.md` - describe what you have running
   - `docs/inventory.md` - list your hardware
   - `docs/QUICK-REFERENCE.md` - your IPs and URLs
   - `docs/network.md` - your network configuration
   - Create server docs in `docs/servers/` for each server
   - Create service docs in `docs/services/` for each service
5. Update `mkdocs.yml` navigation to match your files
6. Remove sections you don't need (e.g., Home Assistant if not used)

### Preview Your Docs

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Serve locally
mkdocs serve
```

Visit `http://127.0.0.1:8000` to preview your documentation site.

## Structure

```
.
├── CLAUDE.md                    # AI assistant instructions (with setup wizard)
├── README.md                    # This file
├── mkdocs.yml                   # MkDocs configuration
├── requirements.txt             # Python dependencies
│
└── docs/
    ├── README.md                # Documentation home page
    ├── current-state.md         # What's running right now
    ├── inventory.md             # Hardware inventory (single source of truth)
    ├── QUICK-REFERENCE.md       # IPs, URLs, common commands
    ├── architecture.md          # Design goals and server roles
    ├── network.md               # Network configuration and firewall
    ├── CHANGELOG.md             # Change tracking
    ├── LESSONS-LEARNED.md       # Mistakes and wisdom
    │
    ├── servers/                 # Per-server documentation
    ├── services/                # Per-service documentation
    │   └── home-assistant/      # Optional HA module
    ├── recovery/                # Backup and disaster recovery
    ├── procedures/              # Migration and one-time procedures
    ├── projects/                # Learning notes and project docs
    └── templates/               # Reusable templates
```

## Philosophy

This template follows these documentation principles:

- **Recovery-grade**: Sufficient to rebuild everything from scratch
- **Single source of truth**: Each piece of information lives in one place
- **Decision tracking**: Document WHY, not just WHAT
- **Living document**: Updated as your homelab evolves
- **Version controlled**: All changes tracked in git

## Customization

### Don't Need Home Assistant?
Delete `docs/services/home-assistant/` and remove the Home Assistant section from `mkdocs.yml`.

### Different Services?
Use `docs/templates/service-template.md` as a starting point for any service. Copy it to `docs/services/your-service.md` and fill in the details.

### More Servers?
Copy the structure from `docs/servers/infra-server.md` and add a new entry to `docs/inventory.md`.

## Contributing

This template is based on a real homelab documentation setup. Suggestions and improvements are welcome via issues and pull requests.

## License

MIT
