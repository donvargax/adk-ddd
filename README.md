# ADK Agent with DDD Utilities

A production-ready ReAct agent built with Google's Agent Development Kit (ADK), featuring robust settings management and Jinja2 template rendering utilities from Domain-Driven Design patterns.

## Features

- **ADK ReAct Agent**: Production-ready agent with example tools (weather, time)
- **Settings Management**: Pydantic-based configuration with environment variable support
- **Template Rendering**: Jinja2 templates for dynamic content generation
- **Comprehensive Dev Tooling**: Pre-commit hooks, multiple linters, type checking
- **Agent Engine Deployment**: One-command deployment to Vertex AI
- **Cross-Platform**: Works on Windows, macOS, and Linux using poethepoet

## Quick Start

```bash
# Install dependencies
poe install

# Launch local playground
poe playground
```

## Commands

| Command          | Description              |
| ---------------- | ------------------------ |
| `poe install`    | Install dependencies     |
| `poe playground` | Launch ADK playground    |
| `poe deploy`     | Deploy to Vertex AI      |
| `poe tests`      | Run all tests and checks |
| `poe pytest`     | Run tests with coverage  |
| `poe chores`     | Auto-fix formatting      |
| `poe lock`       | Update dependencies      |

## Project Structure

```
├── app/                    # Main package
│   ├── agent.py            # Agent with example tools
│   ├── agent_engine_app.py # Agent Engine wrapper
│   ├── app_utils/          # Settings, templates, telemetry
│   └── templates/          # Jinja2 templates
├── tests/                  # Unit and integration tests
└── docs/dev/               # Developer documentation
```

## Development

See [AGENTS.md](./AGENTS.md) for best practices and [docs/dev/](./docs/dev/) for comprehensive guides.

## License

[LICENSE](./LICENSE)
