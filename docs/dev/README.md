# Developer Documentation

Welcome to the developer documentation! This directory contains comprehensive guides for working with this ADK agent project's features, tools, and workflows.

## Getting Started

New to this project? Start here:

1. **Project Commands** - Use `poe <task>` for all development tasks (cross-platform)
2. **[Settings](./settings.md)** - Environment configuration and settings management
3. **[Templates](./templates.md)** - Jinja2 templating for dynamic content

## ADK Agent Development

This project is built with Google's Agent Development Kit (ADK) for creating production-ready AI agents.

### Core Concepts

- **Agent Definition**: `app/agent.py` - Define your agent with tools and instructions
- **Tools**: Python functions that become agent capabilities
- **Agent Engine**: Vertex AI managed service for deploying agents
- **Local Testing**: `poe playground` launches a web interface for testing

### Key Commands

```bash
poe playground    # Launch local ADK playground with auto-reload
poe deploy        # Deploy agent to Vertex AI Agent Engine
poe tests         # Run all tests (unit + integration)
```

### Agent Tools

Tools are Python functions with docstrings. The docstring becomes the tool description for the LLM:

```python
def my_tool(query: str) -> str:
    """Brief description of what this tool does.

    Args:
        query: Input parameter description.

    Returns:
        Description of return value.
    """
    return result
```

Add tools to your agent in `app/agent.py` by including them in the `tools` list.

## Core Features

### [Settings](./settings.md)

Pydantic-based settings management with environment variable support. Settings are located in `app/app_utils/settings.py`.

### [Templates](./templates.md)

Jinja2 templating for dynamic content generation. Templates are in `app/templates/` with the engine accessible via `app/app_utils/jinja`.

## Development Practices

### [Testing](./testing.md)

Comprehensive testing guide covering:
- Unit tests for utilities (`tests/unit/`)
- Integration tests for agents (`tests/integration/`)
- pytest, fixtures, async testing, and code coverage

### [Documentation](./documentation.md)

Standards and best practices for writing and maintaining project documentation.

### [GitHub Actions](./github.md)

CI/CD workflows for testing, linting, building, and deployment automation.

## Project Structure

```
app/                    # Main application package
├── agent.py            # Agent definition with tools
├── agent_engine_app.py # Agent Engine wrapper
├── app_utils/          # Utilities
│   ├── settings.py     # Settings management
│   ├── jinja.py        # Template engine
│   ├── telemetry.py    # Observability
│   ├── typing.py       # Type definitions
│   └── deploy.py       # Deployment CLI
└── templates/          # Jinja2 templates

tests/
├── unit/               # Unit tests
└── integration/        # Integration tests
```

## DDD Utilities

This project preserves Domain-Driven Design utilities for robust configuration and templating:

- **Settings**: Pydantic-based configuration with environment variable support
- **Templates**: Jinja2 template engine with autoescape security
- Both integrated seamlessly with the ADK agent architecture

## Documentation Standards

All documentation in this project follows the standards outlined in [documentation.md](./documentation.md). When adding new documentation:

- Use real, working code examples from this project
- Include practical usage patterns
- Test all code examples before publishing
- Keep documentation updated as code changes
- Follow the established structure and style

## Quick Reference

### Essential Commands

```bash
poe install       # Set up development environment
poe playground    # Launch local agent playground
poe tests         # Run full test suite
poe chores        # Fix formatting issues
poe deploy        # Deploy to Vertex AI
```

### Import Paths

```python
# Settings
from app.app_utils.settings import settings

# Templates
from app.app_utils.jinja import env

# Agent
from app.agent import root_agent
```

### Configuration

- Environment variables: `.env` file (see `.env.example`)
- Settings class: `app/app_utils/settings.py`
- Required for deployment: `GOOGLE_CLOUD_PROJECT`, `GOOGLE_CLOUD_LOCATION`

---

*This documentation is maintained by the development team. If you find issues or have suggestions, please contribute improvements!*
