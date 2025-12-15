# Contributing to Circular Protocol Python SDK

Thank you for your interest in contributing to the Circular Protocol Python SDK!

## Development Environment

### Prerequisites

- **Python**: 3.8 or higher
- **pip**: Latest version recommended
- **Virtual Environment**: Recommended for isolated development

### Setup

```bash
# Clone repository
git clone https://github.com/circular-protocol/circular-py.git
cd circular-py

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install package in editable mode
pip install -e .

# Install development dependencies
pip install pytest pytest-cov mypy black flake8
```

### Available Commands

```bash
# Testing
pytest                          # Run all tests
pytest tests/test_specific.py   # Run specific test file
pytest -v                       # Verbose output
pytest --cov=circular_protocol_api  # With coverage report

# Code Quality
black .                         # Format code
flake8 circular_protocol_api/   # Check code style
mypy circular_protocol_api/     # Type checking

# Package
pip install -e .                # Install in editable mode
python setup.py sdist bdist_wheel  # Build distribution
```

## Testing

### Test Structure

Write tests in the `tests/` directory following pytest conventions:

```python
import pytest
from circular_protocol_api import CircularProtocolAPI


def test_check_wallet():
    """Test wallet existence check."""
    api = CircularProtocolAPI()
    blockchain = "0x8a20baa40c45dc5055aeb26197c203e576ef389d9acb171bd62da11dc5ad72b2"
    address = "0xbd1d7ff426d094605a0902c78812dded6bbebdb42b20d9c722dc87bde0f30f44"
    
    result = api.check_wallet(blockchain, address)
    
    assert result is not None
    assert "Result" in result
    assert result["Result"] == 200
```

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=circular_protocol_api --cov-report=html

# Run specific test
pytest tests/test_wallet.py::test_check_wallet

# Run with verbose output
pytest -v -s
```

## Code Style

### Python Conventions

- **PEP 8**: Follow Python's style guide
- **Type Hints**: Use type annotations for function parameters and return values
- **Docstrings**: Use Google or NumPy style docstrings
- **Naming**: snake_case for functions/variables, PascalCase for classes

Example:

```python
def get_wallet_nonce(self, blockchain: str, address: str) -> dict:
    """
    Retrieve the nonce for a specific wallet.

    Args:
        blockchain: The blockchain identifier (hex string)
        address: The wallet address (hex string)

    Returns:
        dict: API response containing the nonce value

    Raises:
        ValueError: If blockchain or address format is invalid
    """
    # Implementation
    pass
```

### Code Formatting

Use **Black** for automatic code formatting:

```bash
# Format all Python files
black .

# Check without modifying
black --check .
```

### Linting

Use **flake8** for style checking:

```bash
# Check all files
flake8 circular_protocol_api/

# With custom config
flake8 --max-line-length=100 circular_protocol_api/
```

### Type Checking

Use **mypy** for static type analysis:

```bash
# Type check the package
mypy circular_protocol_api/

# Strict mode
mypy --strict circular_protocol_api/
```

## Pull Request Process

### Before Submitting

1. **Create an issue** describing the bug or feature
2. **Fork the repository** and create a branch from `main`
3. **Write tests** for your changes
4. **Ensure all tests pass**: `pytest`
5. **Format your code**: `black .`
6. **Check linting**: `flake8 circular_protocol_api/`
7. **Update documentation** if needed

### PR Checklist

- [ ] All tests pass (`pytest`)
- [ ] Code is formatted (`black .`)
- [ ] Linting passes (`flake8`)
- [ ] Type hints added where applicable
- [ ] Docstrings added for new functions/classes
- [ ] CHANGELOG.md updated (for user-facing changes)
- [ ] README.md updated (if API changes)
- [ ] Commit messages are descriptive

### Commit Message Format

Use clear, descriptive commit messages:

```
Add support for contract call verification

- Implement signature verification for contract calls
- Add tests for verification edge cases
- Update documentation with examples
```

For conventional commits:

```
feat: add wallet history pagination support
fix: correct nonce calculation for multi-sig wallets
docs: update README with new examples
test: add integration tests for transaction methods
chore: update dependencies to latest versions
```

## Backwards Compatibility

### Breaking Changes NOT Allowed (without major version bump)

- Changing function signatures
- Removing public methods or classes
- Changing response structure
- Changing default behavior

### Deprecation Process

If you need to deprecate a feature:

1. Add a `DeprecationWarning`
2. Update documentation with migration path
3. Keep deprecated feature for at least one minor version
4. Document in CHANGELOG.md

Example:

```python
import warnings

def old_method(self):
    warnings.warn(
        "old_method is deprecated, use new_method instead",
        DeprecationWarning,
        stacklevel=2
    )
    return self.new_method()
```

## Version Management

- **Version location**: `pyproject.toml` and `setup.py`
- **Versioning scheme**: [Semantic Versioning](https://semver.org/)
  - MAJOR: Breaking changes
  - MINOR: New features (backwards compatible)
  - PATCH: Bug fixes

## Release Process

Releases are managed by maintainers:

1. Update version in `pyproject.toml` and `setup.py`
2. Update `CHANGELOG.md`
3. Create git tag: `git tag -a v1.0.x -m "Release v1.0.x"`
4. Push tag: `git push origin v1.0.x`
5. Build and publish to PyPI:
   ```bash
   python -m build
   twine upload dist/*
   ```

## Development Best Practices

### Virtual Environments

Always use virtual environments:

```bash
# Create
python -m venv venv

# Activate (Linux/Mac)
source venv/bin/activate

# Activate (Windows)
venv\Scripts\activate

# Deactivate
deactivate
```

### Dependencies

- Keep `requirements.txt` and `pyproject.toml` in sync
- Pin major versions only (e.g., `requests>=2.32.3`)
- Avoid unnecessary dependencies

### Error Handling

- Use specific exception types
- Provide helpful error messages
- Don't catch exceptions you can't handle

```python
# Good
if not self._is_valid_address(address):
    raise ValueError(f"Invalid address format: {address}")

# Bad
try:
    # something
except Exception:
    pass  # Silent failure
```

## Documentation

### Docstrings

Every public function should have a docstring:

```python
def get_transaction(self, blockchain: str, tx_hash: str) -> dict:
    """
    Retrieve transaction details by hash.

    Args:
        blockchain: The blockchain identifier
        tx_hash: The transaction hash

    Returns:
        dict: Transaction details including:
            - Result: Status code (200 for success)
            - Response: Transaction data

    Raises:
        ValueError: If parameters are invalid

    Example:
        >>> api = CircularProtocolAPI()
        >>> tx = api.get_transaction(blockchain, tx_hash)
        >>> print(tx['Response'])
    """
```

### README Updates

Update README.md when:
- Adding new public methods
- Changing usage examples
- Updating installation instructions

## Questions?

- **Bug reports**: File an issue with reproduction steps
- **Feature requests**: Open an issue for discussion first
- **Questions**: Use GitHub Discussions
- **Security**: Email security@circularlabs.io

## Code of Conduct

Be respectful, inclusive, and professional. We're all here to build great software together.

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

**Last Updated**: 2025-12-13
