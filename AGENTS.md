# AGENTS Guidelines for This Repository

This repository contains the Python SDK for the Circular Protocol API. When working on the project interactively with an agent (e.g., Codex CLI, Gemini CLI, Cursor, Claude Code, Open Code or other AI coding assistants), please follow the guidelines below to ensure a smooth development experience.

## 1. Development Environment Setup

* **Create and use a virtual environment** for isolated dependency management:
  ```bash
  python -m venv venv
  source venv/bin/activate  # On Windows: venv\Scripts\activate
  ```

* **Install the package in editable mode** for active development:
  ```bash
  pip install -e .
  ```

* **Keep dependencies up to date** by reviewing `pyproject.toml` and `requirements.txt`:
  ```bash
  pip install -r requirements.txt
  ```

## 2. Code Quality and Standards

* **Follow PEP 8** Python style guidelines for consistency.
* **Use type hints** where appropriate to improve code clarity and catch potential errors early.
* **Write docstrings** for all public modules, functions, classes, and methods following the Google or NumPy docstring style.
* **Test your changes** before committing - add unit tests for new functionality.

## 3. Project Structure

* `circular_protocol_api/` - Main package directory containing the SDK implementation
* `setup.py` and `pyproject.toml` - Package configuration and metadata
* `requirements.txt` - Project dependencies
* `verify_import.py` - Import verification script

## 4. Testing and Verification

* **Run the import verification script** to ensure the package is properly installed:
  ```bash
  python verify_import.py
  ```

* **Test locally before pushing** - Write and run unit tests for any new functionality:
  ```bash
  python -m pytest  # If pytest is configured
  # Or run individual test scripts
  python tests/test_<module>.py
  ```

* **Verify package installation** in a clean environment before releasing:
  ```bash
  pip install .
  ```

## 5. Version Management

* Update the version in **both** `pyproject.toml` and `setup.py` when making releases.
* Follow [Semantic Versioning](https://semver.org/) (MAJOR.MINOR.PATCH).
* Current version: `1.0.11`

## 6. Useful Commands Recap

| Command                          | Purpose                                              |
| -------------------------------- | ---------------------------------------------------- |
| `pip install -e .`               | Install package in editable/development mode         |
| `pip install .`                  | Install the package from source                      |
| `python verify_import.py`        | Verify the package can be imported correctly         |
| `python -m pytest`               | Run test suite (if configured)                       |
| `pip install --upgrade requests` | Update specific dependencies                         |
| `python setup.py sdist bdist_wheel` | Build distribution packages                      |

## 7. API Documentation

* Refer to the [Circular Protocol Documentation](https://circular-protocol.gitbook.io/standard-apis) for API endpoints and usage patterns.
* Keep README.md examples up to date with any API changes.

---

Following these practices ensures that agent-assisted development remains efficient and maintains code quality. When in doubt, test changes in a fresh virtual environment to catch any dependency or import issues early.
