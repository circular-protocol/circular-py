"""
LLMs.txt/AGENTS.md Metadata:
Circular Protocol - Standard APIs SDK
This module 'crypto_service.py' provides cryptographic functions for the
Circular Protocol SDK. It handles ECDSA key generation, message signing,
and signature verification using the SECP256k1 curve (Bitcoin/Ethereum standard).

Part of: Circular Protocol Python SDK
Domain: Standard API / Blockchain Interaction
"""

# Author: Danny De Novi (Original), Refactored for modular architecture
# Last Modified: 2025-12-12
# Purpose: Circular Python SDK - Cryptographic Services

import hashlib
from ecdsa import SigningKey, VerifyingKey, SECP256k1
from ecdsa.util import sigencode_der
from ecdsa.rfc6979 import generate_k


def signMessage(message: str, private_key: str) -> str:
    """
    Sign a message using ECDSA with deterministic k (RFC 6979).
    
    Args:
        message: Message string to sign
        private_key: Private key as hex string
        
    Returns:
        DER-encoded signature as hex string
    """
    key = SigningKey.from_string(bytes.fromhex(private_key), curve=SECP256k1)
    msgHash = hashlib.sha256(message.encode()).digest()
    
    # Generate a deterministic k value (RFC 6979)
    k = generate_k(
        key.curve.order,                       # Order of the curve
        key.privkey.secret_multiplier,         # Private key multiplier
        hash_func=hashlib.sha256,              # Hash function
        data=msgHash                           # Data to hash
    )
    # Sign the message using the private key and the deterministic k value
    signature = key.sign_digest(msgHash, sigencode=sigencode_der, k=k)
    return signature.hex()


def verifySignature(publicKey: str, message: str, signature: bytes) -> bool:
    """
    Verify an ECDSA signature.
    
    Args:
        publicKey: Public key as hex string
        message: Original message that was signed
        signature: Signature bytes to verify
        
    Returns:
        True if signature is valid, False otherwise
    """
    key = VerifyingKey.from_string(bytes.fromhex(publicKey), curve=SECP256k1)
    msgHash = hashlib.sha256(message.encode()).digest()
    return key.verify(signature, msgHash)


def getPublicKey(privateKey: str) -> str:
    """
    Derive public key from private key.
    
    Args:
        privateKey: Private key as hex string
        
    Returns:
        Public key as hex string
    """
    key = SigningKey.from_string(bytes.fromhex(privateKey), curve=SECP256k1)
    return key.get_verifying_key().to_string().hex()


class CryptoService:
    """
    Stateless cryptographic service class.
    Provides class-level access to crypto functions for dependency injection.
    """
    
    @staticmethod
    def sign_message(message: str, private_key: str) -> str:
        """Sign a message with the given private key."""
        return signMessage(message, private_key)
    
    @staticmethod
    def verify_signature(public_key: str, message: str, signature: bytes) -> bool:
        """Verify a message signature."""
        return verifySignature(public_key, message, signature)
    
    @staticmethod
    def get_public_key(private_key: str) -> str:
        """Derive public key from private key."""
        return getPublicKey(private_key)
