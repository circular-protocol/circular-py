"""
LLMs.txt/AGENTS.md Metadata:
Circular Protocol - Standard APIs SDK
This module is the package entry point for the Circular Protocol Python SDK.
It exposes the main CircularProtocolAPI facade class and provides access to
modular API components organized by functional groups.

Part of: Circular Protocol Python SDK
Domain: Standard API / Blockchain Interaction
"""

# Main Facade (backward compatible)
from .circular_protocol_api import CircularProtocolAPI

# Modular APIs (organized by functional group)
from .wallet.wallet import WalletAPI
from .contract.contract import ContractAPI
from .blockchain.block import BlockchainAPI
from .blockchain.transaction import TransactionAPI
from .blockchain.asset import AssetAPI
from .blockchain.domain import DomainAPI
from .blockchain.voucher import VoucherAPI

# Crypto services
from .crypto.crypto_service import CryptoService, signMessage, verifySignature, getPublicKey

# Core utilities
from .core import utils
from .core import nag_functions
from .core.circular_exception import CircularException, BlockchainNotFoundException, TokenNotFoundException

# Backward compatibility: expose helper module
from . import helper

__all__ = [
    # Main facade (primary usage)
    'CircularProtocolAPI',
    # Modular APIs
    'WalletAPI',
    'ContractAPI',
    'BlockchainAPI',
    'TransactionAPI',
    'AssetAPI',
    'DomainAPI',
    'VoucherAPI',
    'CryptoService',
    # Utilities
    'utils',
    'nag_functions',
    'helper',
]