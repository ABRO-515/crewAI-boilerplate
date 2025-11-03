# crewAI Boilerplate

**Created by:** Rasil Abro  
**Python Version:** 3.10+  
**Package Manager:** uv

## Introduction

This production-ready boilerplate provides a streamlined setup for working with the crewAI framework, allowing developers to quickly integrate AI-driven content creation features into their projects. It is designed to be flexible and extendable, enabling users to modify and customize the AI agents to perform a wide range of tasks beyond the default setup.

With minimal configuration, this boilerplate serves as a solid foundation for automating tasks like content creation, research, or any AI-driven process, making it ideal for developers, content marketers, and digital strategists. The initial setup is ready to go, and can be tailored to suit specific needs.

## Production-Ready Features

This boilerplate includes enterprise-grade features for production deployments:

- ✅ **Environment Variable Validation**: Automatic validation of required API keys and configuration on startup
- ✅ **Structured Logging**: JSON-formatted logs using structlog for better observability and debugging
- ✅ **Comprehensive Error Handling**: Robust error handling with proper exception logging and context
- ✅ **Configuration Management**: Centralized configuration management with validation
- ✅ **Type Safety**: Type hints throughout the codebase for better maintainability
- ✅ **Timeout Handling**: Network requests include timeout protection to prevent hanging
- ✅ **Dependency Management**: Proper dependency management with `pyproject.toml` and version pinning

## Current Core Capabilities

- **Automated Research:** Gathers relevant, up-to-date information using advanced web scraping techniques through Firecrawl integration.
- **Intelligent Planning:** Creates a coherent and logical outline for content based on collected data.
- **AI-Powered Writing:** Utilizes configurable LLM models (OpenAI, Gemini, DeepSeek, Anthropic) to generate high-quality, structured text.
- **Multi-Provider Support:** Switch between different LLM providers with a single configuration change - no code modifications needed.
- **SEO Optimization:** Implements keyword optimization, meta description creation, and proper heading structure.
- **Customizable Agents:** Modify or extend the built-in AI agents to handle other tasks or processes, tailored to specific workflows.

## Getting Started

### Prerequisites

Ensure your development environment meets the following requirements:

- Python 3.10 or higher
- uv package manager
- API keys for OpenAI and Firecrawl services

### Installation

1. Clone the boilerplate repository:

    ```bash
    git clone https://github.com/yourusername/crewAI-Boilerplate.git
    cd crewAI-Boilerplate
    ```

2. Install uv:

    **On macOS and Linux:**
    ```bash
    curl -LsSf https://astral.sh/uv/install.sh | sh
    ```

    **On Windows (PowerShell):**
    ```powershell
    powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
    ```

    Alternatively, you can install uv using pip:
    ```bash
    pip install uv
    ```

3. Create virtual environment and install dependencies:

    ```bash
    uv venv
    uv sync
    ```

    Activate the virtual environment:
    ```bash
    # On macOS/Linux
    source .venv/bin/activate
    
    # On Windows
    .venv\Scripts\activate
    ```

### Configuration

1. Create a `.env` file in the project root:

    ```bash
    # On Linux/macOS
    touch .env
    
    # On Windows (PowerShell)
    New-Item .env
    ```

2. Add your configuration in the `.env` file. The boilerplate now supports multiple LLM providers:

    #### Basic Configuration (Required)

    ```bash
    # Choose your LLM provider: openai, gemini, deepseek, or anthropic
    MODEL_PROVIDER=openai
    
    # Model name for the selected provider
    MODEL_NAME=gpt-4o
    
    # API key for your chosen provider
    OPENAI_API_KEY=your_openai_api_key_here
    # OR for other providers:
    # GOOGLE_API_KEY=your_google_api_key_here      # For Gemini
    # DEEPSEEK_API_KEY=your_deepseek_api_key_here  # For DeepSeek
    # ANTHROPIC_API_KEY=your_anthropic_api_key_here # For Anthropic
    
    # Firecrawl API key (required for web scraping)
    FIRECRAWL_API_KEY=your_firecrawl_api_key_here
    ```

    #### Advanced Configuration (Optional)

    ```bash
    # Model temperature (0.0-2.0 for most providers, 0.0-1.0 for Anthropic)
    # Leave unset to use provider defaults
    MODEL_TEMPERATURE=
    
    # Logging level: DEBUG, INFO, WARNING, ERROR, CRITICAL
    LOG_LEVEL=INFO
    ```

    **Note:** The application validates all required environment variables on startup. You'll receive clear error messages if any are missing.

    #### Supported Providers

    | Provider | Environment Variable | Example Model Names | Install Dependencies |
    |----------|---------------------|---------------------|---------------------|
    | **OpenAI** | `OPENAI_API_KEY` | `gpt-4o`, `gpt-4o-mini`, `gpt-4-turbo` | Included by default |
    | **Gemini** | `GOOGLE_API_KEY` | `gemini-pro`, `gemini-1.5-pro`, `gemini-1.5-flash` | `uv sync --extra gemini` |
    | **DeepSeek** | `DEEPSEEK_API_KEY` | `deepseek-chat`, `deepseek-coder` | Included by default |
    | **Anthropic** | `ANTHROPIC_API_KEY` | `claude-3-5-sonnet-20241022`, `claude-3-opus-20240229` | `uv sync --extra anthropic` |

    #### Installing Provider Dependencies

    For Gemini and Anthropic, you need to install additional dependencies:

    ```bash
    # Install Gemini support
    uv sync --extra gemini
    
    # Install Anthropic support
    uv sync --extra anthropic
    
    # Or install all providers at once
    uv sync --extra all-providers
    ```

    #### Switching Between Providers

    **To switch providers, simply update your `.env` file:**

    ```bash
    # Switch to Gemini
    MODEL_PROVIDER=gemini
    MODEL_NAME=gemini-1.5-pro
    GOOGLE_API_KEY=your_google_api_key_here
    
    # Switch to DeepSeek
    MODEL_PROVIDER=deepseek
    MODEL_NAME=deepseek-chat
    DEEPSEEK_API_KEY=your_deepseek_api_key_here
    
    # Switch to Anthropic
    MODEL_PROVIDER=anthropic
    MODEL_NAME=claude-3-5-sonnet-20241022
    ANTHROPIC_API_KEY=your_anthropic_api_key_here
    ```

    No code changes needed! The entire application will automatically use your selected provider.

    #### Obtaining API Keys

    - **OpenAI**: Visit [OpenAI Platform](https://platform.openai.com/docs/overview)
    - **Google (Gemini)**: Visit [Google AI Studio](https://aistudio.google.com/app/apikey)
    - **DeepSeek**: Visit [DeepSeek Platform](https://platform.deepseek.com/)
    - **Anthropic**: Visit [Anthropic Console](https://console.anthropic.com/)
    - **Firecrawl**: Visit [Firecrawl Platform](https://www.firecrawl.dev/)
    
    Ensure that these keys are kept confidential and never shared publicly or committed to version control.

3. Modify the agent configurations and tasks in the `config/agents.yaml` and `config/tasks.yaml` files to suit your needs.

## Usage

### Basic Commands

Run the following command to initialize the framework:

```bash
uv run crew-ai-boilerplate
```

Or activate the virtual environment first and then run:
```bash
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
crew-ai-boilerplate
```

### Available Commands

- `uv run run_crew` - Run the crew with default settings
- `uv run train <iterations> <filename>` - Train the crew for specified iterations
- `uv run replay <task_id>` - Replay from a specific task ID
- `uv run test <iterations> <model_name>` - Test the crew with specified iterations and model

**Example:**
```bash
uv run train 10 training_output.json
uv run test 5 gpt-4o-mini
uv run replay task_abc123
```

This will launch the default setup, which includes content creation. To customize agents or tasks, edit the configuration files and re-run the command. You can extend this boilerplate to suit a variety of AI-driven workflows.

### Logging

The application uses structured logging (JSON format) which provides:
- Better debugging with context-rich log entries
- Easy integration with log aggregation tools (ELK, Splunk, etc.)
- Configurable log levels via `LOG_LEVEL` environment variable

Logs are output to stdout in JSON format, making them easy to parse and analyze in production environments.

## Project Structure
```
crewAI-Boilerplate/
├── src/
│   └── crew_ai/
│       ├── config/
│       │   ├── agents.yaml    # Defines AI agent configurations
│       │   └── tasks.yaml     # Specifies tasks for AI agents
│       ├── tools/
│       │   ├── summarizer_tool.py    # Text summarization utility
│       │   ├── custom_tool.py        # Extensible custom functionality
│       │   ├── api_fetch.py          # API fetching tool with error handling
│       │   └── __init__.py
│       ├── __init__.py
│       ├── config.py          # Environment validation & configuration management
│       ├── main.py            # CLI entry point with structured logging
│       └── crew.py            # CrewAI crew definition
├── .env.example               # Environment variable template
├── .gitignore
├── blog_post.md                # Generated blog post output
├── new-logs.txt                # CrewAI execution logs
├── pyproject.toml              # Project dependencies & configuration
└── README.md
```

### Key Files

- **`src/crew_ai/config.py`**: Handles environment variable validation, configuration management, and logging setup
- **`src/crew_ai/main.py`**: Main entry point with comprehensive error handling and structured logging
- **`src/crew_ai/tools/api_fetch.py`**: Production-ready API tool with timeout handling and error recovery


## Features in Detail

### Environment Validation
The application validates all required environment variables on startup based on your selected provider, providing clear error messages if any are missing:

**Required (based on provider):**
- `MODEL_PROVIDER` (optional, defaults to `openai`)
- `MODEL_NAME` (optional, defaults to `gpt-4o`)
- Provider-specific API key (e.g., `OPENAI_API_KEY`, `GOOGLE_API_KEY`, etc.)
- `FIRECRAWL_API_KEY` (always required)

**Optional:**
- `MODEL_TEMPERATURE` (provider-specific defaults)
- `LOG_LEVEL` (defaults to `INFO`)

### Multi-Provider Architecture
The boilerplate uses a factory pattern to abstract LLM provider creation, enabling seamless switching between providers:

- **Centralized Configuration:** All model settings in one place (`.env` file)
- **Provider Abstraction:** Factory pattern handles provider-specific initialization
- **Type Safety:** Full type hints and validation
- **Extensible:** Easy to add new providers by implementing the `BaseModelFactory` interface

### Structured Logging
All logs are output in JSON format with contextual information:
- Timestamps in ISO format
- Log levels (DEBUG, INFO, WARNING, ERROR, CRITICAL)
- Structured context fields for better filtering and searching
- Stack traces for exceptions

### Error Handling
- Comprehensive exception handling with proper logging
- Network request timeouts to prevent hanging
- Validation errors with helpful messages
- Graceful degradation where appropriate

## Contributing

This boilerplate is designed to be extended. Feel free to:
- Add new agents and tasks
- Create custom tools
- Extend the configuration system
- Improve error handling

## License

This project is provided as-is for use as a boilerplate template.

## Credits

Created by **Rasil Abro** - A production-ready boilerplate for building AI agents with CrewAI.

---

For more information on how to use crewAI framework, visit their [documentation](https://docs.crewai.com/).
