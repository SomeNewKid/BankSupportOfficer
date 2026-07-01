# Bank Support Officer

Bank Support Officer is a small Python command-line sample for exploring the
Pydantic AI framework. It accepts a bank-support question, looks up sample
customer data from an in-memory SQLite database, and prints structured support
advice from an OpenAI-backed agent.

> [!WARNING]
> This is an experimental project and should not be considered production-ready.

The project is based on the Pydantic AI bank-support example. The code is kept
small so the core Pydantic AI ideas stay visible: typed dependencies, dynamic
instructions, tools, and structured output.

## What It Does

The CLI accepts a prompt such as:

```powershell
.\.venv\Scripts\python.exe -m bank_support_officer "What is my balance?"
```

The agent then:

- creates an in-memory SQLite database with one sample customer
- passes the current customer ID and database wrapper as typed dependencies
- adds the customer's name to the agent instructions
- exposes a balance lookup as an agent tool
- asks an OpenAI model for structured support advice
- prints the advice, and flags card-blocking responses when required

The structured response contains:

- `support_advice`: the message to show the customer
- `block_card`: whether the card should be blocked
- `risk`: the model's risk score for the query

## Requirements

- Python 3.11.
- PowerShell on Windows.
- An `OPENAI_API_KEY` environment variable for OpenAI model calls.

## Setup

Create the virtual environment and install the project with development
dependencies:

```powershell
.\scripts\setup-dev.ps1
```

The setup script expects Python 3.11 at the path configured in
`scripts\setup-dev.ps1`.

## Running

Run the support agent from the repository root:

```powershell
.\.venv\Scripts\python.exe -m bank_support_officer "What is my balance?"
```

You can try other prompts, for example:

```powershell
.\.venv\Scripts\python.exe -m bank_support_officer "I have lost my credit card."
```

Agent behavior and exact wording can vary between runs because the final answer
is model-driven.

## Development Checks

Run formatting, linting, type checking, and tests:

```powershell
.\scripts\check.ps1
```

This runs:

- `ruff format .`
- `ruff check .`
- `pyright`
- `pytest`

## Project Structure

```text
src/bank_support_officer/
  __main__.py  Package entry point for python -m bank_support_officer
  agent.py     Pydantic AI agent setup, dynamic instructions, and tool
  cli.py       Command-line entry point and sample SQLite database setup
  models.py    Database wrapper, dependency dataclass, and output model

tests/
  test_smoke.py

scripts/
  setup-dev.ps1
  check.ps1
```

## Notes

This project is a Pydantic AI learning exercise, not a real banking support
system. The database is an in-memory sample database with a single hard-coded
customer. It is intended to make dependency injection and tool calls easy to
see.

OpenAI API calls may incur usage costs. The configured model is currently
`openai:gpt-5.2`.

## Third-Party Notices

This project has a direct runtime dependency on `pydantic-ai-slim[openai]`.
See the package's PyPI license metadata and the metadata for its transitive
dependencies, including `pydantic` and `openai`, for full license and notice
terms.

## License

GNU General Public License v3.0. See the `LICENSE` file for details.
