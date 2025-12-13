"""
LLMs.txt/AGENTS.md Metadata:
Circular Protocol - Standard APIs SDK
This file 'helper.py' is a BACKWARD COMPATIBILITY shim for the Circular Protocol SDK.
It re-exports all functions from core/utils.py and crypto/crypto_service.py to maintain
compatibility with existing code that imports from helper.py.

Part of: Circular Protocol Python SDK
Domain: Standard API / Blockchain Interaction

DEPRECATED: New code should import from core.utils or crypto.crypto_service directly.
"""

# Re-export all utility functions
from .core.utils import (
    sendRequest,
    padNumber,
    getFormattedTimestamp,
    stringToHex,
    hexToString,
    hexFix,
    sha256,
    setParameter,
)

# Re-export all crypto functions
from .crypto.crypto_service import (
    signMessage,
    verifySignature,
    getPublicKey,
)

# Re-export datetime for backward compatibility
from datetime import datetime, timezone

__all__ = [
    'sendRequest',
    'padNumber',
    'getFormattedTimestamp',
    'stringToHex',
    'hexToString',
    'hexFix',
    'sha256',
    'setParameter',
    'signMessage',
    'verifySignature',
    'getPublicKey',
    'datetime',
    'timezone',
]
