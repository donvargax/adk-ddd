# Agent Instructions

You should always follow the best practices outlined in this document. If there is a valid reason why you cannot follow one of these practices, you should inform the user and document the reasons.

Before beginning any task, make sure you review the documentation (`docs/dev/` and `README.md`), the existing tests to understand the project, and the task runner (poethepoet tasks in `pyproject.toml`) to understand what dev tools are available and how to use them.

## Important Commands

### Development Environment Setup

```bash
poe install       # Install dependencies and set up virtual environment
poe sync          # Sync dependencies with uv.lock
poe pre-commit    # Install pre-commit hooks
```

### ADK Agent Development

```bash
poe playground    # Launch ADK playground with auto-reload (local testing)
poe deploy        # Deploy agent to Vertex AI Agent Engine
```

The playground command starts a local ADK web interface where you can test your agent interactively. The agent automatically reloads when you make code changes to `app/agent.py`.

### File Operations

```bash
git mv old_path new_path # ALWAYS use git mv for moving or renaming files
```

**CRITICAL**: When moving or renaming files in a git repository, you MUST use `git mv` instead of regular `mv` or file manipulation tools. This ensures git properly tracks the file history and prevents issues with version control.

### Testing and Validation

```bash
poe tests         # Run all tests and checks (pytest, ruff, mypy, dapperdata, tomlsort)
poe pytest        # Run pytest with coverage report (unit + integration)
poe pytest-loud   # Run pytest with debug logging enabled
uv run pytest     # Run pytest directly with uv, adding any arguments and options needed
```

### Code Quality Checks

```bash
poe ruff-check          # Check code with ruff linter
poe black-check         # Check code formatting with ruff format
poe mypy-check          # Run type checking with mypy
poe flake8-check        # Check code with flake8
poe pyright-check       # Run type checking with pyright
poe dapperdata-check    # Check data file formatting
poe tomlsort-check      # Check TOML file linting and formatting
```

### Code Formatting (Auto-fix)

```bash
poe chores              # Run all formatting fixes (ruff, black, dapperdata, tomlsort)
poe ruff-fixes          # Auto-fix ruff issues
poe black-fixes         # Auto-format code with ruff using the black format
poe dapperdata-fixes    # Auto-format data files
poe tomlsort-fixes      # Auto-format TOML files
```

### Dependency Management

```bash
poe lock                        # Update and lock dependencies
poe lock-check                  # Check if lock file is up to date
uv add package_name             # Add a new package dependency
uv add --group dev package_name # Add a dev dependency
uv remove package_name          # Remove a package dependency
```

## Project Structure

This is an ADK (Agent Development Kit) agent project with the following structure:

```
app/                    # Main application package
├── agent.py            # Agent definition with tools
├── agent_engine_app.py # Agent Engine deployment wrapper
├── app_utils/          # Utility modules
│   ├── settings.py     # Pydantic settings management
│   ├── jinja.py        # Jinja2 template engine
│   ├── telemetry.py    # OpenTelemetry observability
│   ├── typing.py       # Type definitions
│   └── deploy.py       # Deployment CLI
└── templates/          # Jinja2 templates

tests/
├── unit/               # Unit tests for utilities
└── integration/        # Integration tests for agent
```

## Best Practices

### General

* Assume the minimum version of Python is 3.10.
* Prefer async libraries and functions over synchronous ones.
* Always define dependencies and tool settings in `pyproject.toml`.
* Prefer existing dependencies over adding new ones when possible.
* For complex code, always consider using third-party libraries instead of writing new code that has to be maintained.
* Use keyword arguments instead of positional arguments when calling functions and methods.
* Do not put `import` statements inside functions unless necessary to prevent circular imports. Imports should be at the top of the file.

### Security

* Always write secure code.
* Never hardcode sensitive data.
* Do not log sensitive data.
* All user input should be validated.
* Never roll your own cryptography system.

### Production Ready

* All generated code should be production ready.
* There should be no stubs "for production".
* There should not be any non-production logic branches in the main code package itself.
* Any code or package differences between Development and Production should be avoided unless absolutely necessary.

### Logging

* Do not use `print` for logging or debugging: use the `getLogger` logger instead.
* Each file should get its own logger using the `__name__` variable for a name.
* Use logging levels to allow developers to enable richer logging while testing than in production.
* Most caught exceptions should be logged with `logger.exception`.

```python
from logging import getLogger
from typing import Dict

logger = getLogger(__name__)

def process_data(data: Dict[str, str]) -> None:
    logger.debug("Starting data processing")
    try:
        result = transform_data(data)
        logger.info("Data processed successfully")
    except ValueError as e:
        logger.exception("Failed to process data")
        raise
```

### Commenting

* Comments should improve code readability and understandability.
* Comments should not simply exist for the sake of existing.
* Examples of good comments include unclear function names/parameters, decisions about settings or function choices, logic descriptions, variable definitions, security risks, edge cases, and advice for developers refactoring or expanding code.
* Comments should be concise, accurate, and add value to the codebase.

### Error Handling

* Do not suppress exceptions unless expected, and handle them properly when suppressing.
* When suppressing exceptions, log them using `logger.exception`.

```python
# Bad: Suppressing without handling
try:
    risky_operation()
except Exception:
    pass  # Never do this

# Good: Proper handling with logging
try:
    risky_operation()
except ValueError as e:
    logger.exception("Operation failed with invalid value")
    raise
except FileNotFoundError:
    logger.warning("File not found, using defaults")
    use_defaults()
```

### Typing

* Everything should be typed: function signatures (including return values), variables, and anything else.
* Use the union operator for multiple allowed types.
* Do not use `Optional`: use a union with `None` (i.e., `str | None`).
* Use typing library metaclasses instead of native types for objects and lists (i.e., `Dict[str, str]` and `List[str]` instead of `dict` or `list`).
* Avoid using `Any` unless absolutely necessary.
* If the schema is defined, use a `dataclass` with properly typed parameters instead of a `dict`.

```python
from dataclasses import dataclass
from typing import Dict, List

# Good: Proper typing
@dataclass
class User:
    name: str
    email: str
    age: int | None = None

def process_users(users: List[User], tags: Dict[str, str]) -> List[str]:
    results: List[str] = []
    for user in users:
        results.append(user.name)
    return results

# Bad: Using dict instead of dataclass (and using native types)
def process_users_bad(users: list[dict], config: dict) -> list:
    pass  # Avoid this
```

### ADK Agent Development

* Agent logic is defined in `app/agent.py`.
* Tools are Python functions with docstrings - the docstring becomes the tool description for the LLM.
* Always provide clear, descriptive docstrings for tools with Args and Returns sections.
* The agent uses a ReAct pattern: Reasoning + Acting in cycles.
* Test agents locally with `poe playground` before deploying.

**Example Tool:**
```python
def my_tool(query: str) -> str:
    """Brief description of what this tool does.

    Args:
        query: Description of the input parameter.

    Returns:
        Description of what the tool returns.
    """
    # Implementation
    return result

# Add to agent in app/agent.py
root_agent = Agent(
    name="root_agent",
    model=Gemini(model="gemini-3-flash-preview"),
    instruction="Your agent's system prompt here",
    tools=[existing_tool, my_tool],
)
```

### Settings

* Manage application settings with the `pydantic-settings` library.
* The main Settings class is located in `app/app_utils/settings.py`.
* Access settings via the singleton: `from app.app_utils.settings import settings`
* Sensitive configuration data should always use Pydantic `SecretStr` or `SecretBytes` types.
* Settings that are allowed to be unset should default to `None` instead of empty strings.
* Define settings with the Pydantic `Field` function and include descriptions for users.

```python
# File: app/app_utils/settings.py
from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    project_name: str = Field(default="adk-agent-from-ddd", description="Project name")
    debug: bool = False

    # Good: Using SecretStr for sensitive data
    api_key: SecretStr | None = Field(
        default=None,
        description="Optional API key for external service"
    )

settings = Settings()
```

**Usage:**
```python
from app.app_utils.settings import settings

project_name = settings.project_name
debug_mode = settings.debug
```

### Templates

* Jinja2 templates are available in `app/templates/`.
* Access the template environment via `from app.app_utils.jinja import env`
* Templates support variables, conditionals, loops, filters, and inheritance.
* Autoescape is enabled by default for security (XSS prevention).

```python
from app.app_utils.jinja import env

# Render from string
template = env.from_string("Hello {{ name }}!")
result = template.render(name="World")

# Load from file (place in app/templates/)
template = env.get_template("my_template.html")
result = template.render(data=my_data)
```

### Testing

* Do not wrap test functions in classes unless there is a specific technical reason: instead prefer single functions.
* Do not use mocks to replace simple dataclasses or Pydantic models unless absolutely necessary: instead create an instance of the appropriate class with desired parameters.
* When adding new code, you should also add appropriate tests to cover that new code.
* The test suite file structure should mirror the main code file structure.

**Test Structure:**
- `tests/unit/` - Unit tests for utilities (settings, jinja, etc.)
- `tests/integration/` - Integration tests for agent functionality and Agent Engine

**Testing ADK Agents:**
```python
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from app.agent import root_agent

def test_agent():
    session_service = InMemorySessionService()
    runner = Runner(agent=root_agent, session_service=session_service, app_name="test")
    # Test agent responses
```

### Files

* Filenames should always be lowercase for better compatibility with case-insensitive filesystems.
* This includes documentation files, except standard files (like `README.md`, `LICENSE`, etc.).
* Developer documentation should live in `docs/dev`.
* New developer documents should be added to the table of contents in `docs/dev/README.md`.
* Agent code lives in `app/agent.py`.
* Agent utilities live in `app/app_utils/`.
* The primary settings file is `app/app_utils/settings.py`.
* Templates go in `app/templates/`.

### Deployment

* Deploy to Vertex AI Agent Engine with `poe deploy`.
* The deployment process exports dependencies, uploads source code, and creates/updates the Agent Engine instance.
* Deployment metadata is tracked in `deployment_metadata.json`.
* Configure environment variables in `.env` (see `.env.example` for template).

**Required Environment Variables for Deployment:**
```bash
GOOGLE_CLOUD_PROJECT=your-project-id
GOOGLE_CLOUD_LOCATION=us-central1
```

**Optional Environment Variables:**
```bash
LOGS_BUCKET_NAME=your-logs-bucket  # For telemetry
OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT=false  # Privacy mode
```

### Developer Environments

* Common developer tasks should be defined as poethepoet tasks in `pyproject.toml` for easy reuse.
* Developer settings should live in the `.env` file, which should be in `.gitignore`.
* A `.env.example` file exists as a template for new developers to create their `.env` file and learn what variables to set.
* Python projects should always use virtual environments at `.venv` in the project root. This should be activated before running tests.
* Use `uv` for Python version management and package installation instead of pyenv and pip for significantly faster installations and automatic Python version handling.
* This project uses poethepoet for cross-platform task running (works on Windows, macOS, Linux).

## ADK-Specific Notes

### Observability

* OpenTelemetry is configured automatically in `app/app_utils/telemetry.py`.
* Telemetry exports to Google Cloud Trace by default.
* Prompt-response logging can be enabled by setting `LOGS_BUCKET_NAME` and `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT=NO_CONTENT`.
* Metadata-only logging is used by default for privacy (no prompt/response content logged).

### Agent Engine

* The Agent Engine wrapper is in `app/agent_engine_app.py`.
* It extends `AdkApp` from Vertex AI templates.
* Provides feedback registration and operation management.
* Handles artifact storage (GCS or in-memory for local testing).

### Local Development

* Use `poe playground` to test agents locally with a web interface.
* The playground supports auto-reload when you modify `app/agent.py`.
* Local testing uses in-memory session management.
* No GCP credentials required for local playground testing.
