"""
LLMs.txt/AGENTS.md Metadata:
Circular Protocol - Standard APIs SDK
This module 'domain.py' provides domain name resolution operations for the
Circular Protocol SDK. It handles domain-to-wallet address resolution on the
Circular Layer 1 Blockchain.

Part of: Circular Protocol Python SDK
Domain: Standard API / Blockchain Interaction
"""

# Author: Danny De Novi (Original), Refactored for modular architecture
# Last Modified: 2025-12-12
# Purpose: Circular Python SDK - Domain Operations

from ..core import nag_functions as nag
from ..core import utils


class DomainAPI:
    """
    Domain operations for the Circular Protocol SDK.
    Handles domain name resolution to wallet addresses.
    """
    
    def __init__(self, nag_url: str, version: str):
        """
        Initialize DomainAPI with NAG configuration.
        
        Args:
            nag_url: Base URL for the Network Access Gateway
            version: SDK version string
        """
        self._nag_url = nag_url
        self._version = version

    def getDomain(self, blockchain: str, name: str) -> dict:
        """
        Resolves the domain name returning the wallet address associated to the domain name.

        Args:
            blockchain: Blockchain name
            name: Domain name

        Returns:
            Wallet address associated to the domain name
        """
        data = {
            'Blockchain': utils.hexFix(blockchain),
            'Domain': utils.stringToHex(name),
            'Version': self._version
        }

        return utils.sendRequest(data, nag._GET_DOMAIN, self._nag_url)
