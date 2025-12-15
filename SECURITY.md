# Security Policy

## Supported Versions

We release patches for security vulnerabilities in the following versions:

| Version | Supported          |
| ------- | ------------------ |
| 1.0.x   | :white_check_mark: |
| < 1.0   | :x:                |

## Reporting a Vulnerability

We take the security of the Circular Protocol Python SDK seriously. If you believe you have found a security vulnerability, please report it to us as described below.

### Where to Report

**Please do NOT report security vulnerabilities through public GitHub issues.**

Instead, please report them via email to:
- **Email**: security@circularlabs.io

If you prefer encrypted communication, please request our PGP key.

### What to Include

Please include the following information in your report:

- **Type of vulnerability** (e.g., cryptographic weakness, input validation issue, etc.)
- **Full paths of source file(s)** related to the manifestation of the vulnerability
- **Location of the affected source code** (tag/branch/commit or direct URL)
- **Step-by-step instructions** to reproduce the issue
- **Proof-of-concept or exploit code** (if possible)
- **Impact of the vulnerability**, including how an attacker might exploit it
- **Your contact information** for follow-up questions

### Response Timeline

- **Initial Response**: Within 48 hours of report submission
- **Vulnerability Assessment**: Within 5 business days
- **Fix Timeline**: Depends on severity and complexity
  - Critical: Within 7 days
  - High: Within 14 days
  - Medium: Within 30 days
  - Low: Next scheduled release

### Security Update Process

1. **Confirmation**: We confirm the vulnerability and determine its severity
2. **Fix Development**: We develop a fix in a private repository
3. **Testing**: Thorough testing of the fix
4. **Release**: Security patch released with credit to reporter (unless anonymity requested)
5. **Disclosure**: Public disclosure after patch is available

### Security Best Practices

When using the Circular Protocol Python SDK:

#### Private Key Management

**NEVER** store private keys in:
- Source code or version control
- Environment variables in public repositories
- Client-side code or frontend applications
- Log files or error messages
- Configuration files committed to git

**DO** store private keys in:
- Secure key management systems (AWS Secrets Manager, HashiCorp Vault, etc.)
- Hardware security modules (HSMs)
- Encrypted environment variables (with restricted access)
- Secure secrets management services

```python
# ❌ NEVER DO THIS
private_key = 'c87509a1c067bbde78beb793e6fa76530b6382a4c0241e5e4a9ec0a0f44dc0d3'

# ✅ DO THIS
import os
private_key = os.environ.get('WALLET_PRIVATE_KEY')
if not private_key:
    raise ValueError('Private key not configured')
```

#### Input Validation

Always validate and sanitize inputs:

```python
import re

def is_valid_address(address: str) -> bool:
    """Validate a Circular Protocol address."""
    # Remove 0x prefix if present
    clean_address = address.replace('0x', '')
    return bool(re.match(r'^[a-fA-F0-9]{64}$', clean_address))

# Validate blockchain names
VALID_BLOCKCHAINS = [
    'Circular Main Public',
    'Circular Secondary Public',
    'Circular Documark Public',
    'Circular SandBox'
]

def validate_blockchain(blockchain: str) -> None:
    if blockchain not in VALID_BLOCKCHAINS:
        raise ValueError(f'Invalid blockchain identifier: {blockchain}')
```

#### Transaction Verification

Always verify transaction parameters before signing:

```python
# Verify transaction before signing
nonce = api.get_wallet_nonce(blockchain, from_address)
print('Transaction Details:')
print(f'From: {from_address}')
print(f'To: {to_address}')
print(f'Amount: {amount}')
print(f'Nonce: {nonce}')

# Confirm before proceeding
signature = api.sign_message(transaction_hash, private_key)
```

#### Network Security

- **Use HTTPS**: Always use HTTPS endpoints for NAG communication
- **Verify Endpoints**: Ensure NAG endpoint URLs are from trusted sources
- **Rate Limiting**: Implement client-side rate limiting to prevent abuse
- **Timeout Handling**: Set appropriate timeouts for API calls using the `requests` library

```python
import requests

# ✅ Good - uses HTTPS and timeout
api = CircularProtocolAPI('https://nag.circularlabs.io/NAG.php?cep=')
response = requests.get(url, timeout=10)

# ❌ Never use: http:// (unencrypted)
```

#### Dependency Security

- Keep dependencies up to date
- Regularly check for vulnerabilities using `pip-audit` or `safety`
- Review dependency changes before updating
- Use virtual environments to isolate dependencies

```bash
# Check for vulnerabilities
pip-audit

# Or use safety
safety check

# Keep dependencies updated
pip list --outdated
pip install --upgrade <package>
```

#### Type Safety

- Use type hints for better security and code clarity
- Consider using `mypy` for static type checking:

```bash
pip install mypy
mypy circular_protocol_api/
```

## Known Security Considerations

### Cryptographic Operations

This SDK uses:
- **secp256k1** elliptic curve (same as Bitcoin/Ethereum)
- **ECDSA** for digital signatures
- **SHA256** hashing algorithm

These are industry-standard cryptographic primitives. However:

- **Randomness**: Ensure your environment has sufficient entropy for key generation
- **Side-channel attacks**: Private keys should never be exposed to untrusted code
- **Timing attacks**: Be cautious when comparing signatures or hashes

### Server-Side Usage Only

**⚠️ This SDK is designed for server-side use**

Using this SDK in client-side applications exposes:
- Private keys to potential attacks
- Transaction signing logic to inspection
- API interactions to public view

For client-side applications:
- Implement a backend API to handle signing
- Never expose private keys to the frontend
- Use hardware wallets or browser extensions for user signatures

### Python Version Compatibility

- **Minimum Python 3.8** is required
- Keep Python updated to receive security patches
- Use `python3 --version` to verify your Python version

```bash
# Recommended: Use virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install circular_protocol_api
```

### Auto-Preprocessing

The SDK automatically preprocesses inputs:
- Strips `0x` prefixes from hex strings
- Converts data types as needed
- Generates timestamps automatically

While this improves developer experience, always:
- Validate inputs before passing to the SDK
- Understand what transformations are applied
- Review transaction data before submitting

## Security Advisories

Security advisories will be published at:
- [GitHub Security Advisories](https://github.com/circular-protocol/circular-py/security/advisories)
- Release notes with `[SECURITY]` tag
- CHANGELOG.md with security section

## Bug Bounty Program

Currently, we do not have a formal bug bounty program. However:
- Significant vulnerabilities may be eligible for recognition
- Contributors will be credited in release notes (unless anonymity requested)
- We appreciate responsible disclosure

## Contact

For security concerns or questions:
- **Security Email**: security@circularlabs.io
- **General Support**: support@circularlabs.io
- **GitHub Issues**: For non-security bugs only

## Acknowledgments

We would like to thank the following individuals for responsibly disclosing security vulnerabilities:

*No vulnerabilities reported yet*

---

**Last Updated**: 2025-12-13
