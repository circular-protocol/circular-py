"""
LLMs.txt/AGENTS.md Metadata:
Circular Protocol - Standard APIs SDK
This module 'voucher.py' provides voucher-related operations for the
Circular Protocol SDK. It handles voucher information queries on the
Circular Layer 1 Blockchain.

Part of: Circular Protocol Python SDK
Domain: Standard API / Blockchain Interaction
"""

# Author: Danny De Novi (Original), Refactored for modular architecture
# Last Modified: 2025-12-12
# Purpose: Circular Python SDK - Voucher Operations

from ..core import nag_functions as nag
from ..core import utils


class VoucherAPI:
    """
    Voucher operations for the Circular Protocol SDK.
    Handles voucher information queries.
    """
    
    def __init__(self, nag_url: str, version: str):
        """
        Initialize VoucherAPI with NAG configuration.
        
        Args:
            nag_url: Base URL for the Network Access Gateway
            version: SDK version string
        """
        self._nag_url = nag_url
        self._version = version

    def getVoucher(self, blockchain: str, code: str) -> dict:
        """
        Retrieves the voucher information.

        Args:
            blockchain: Blockchain name
            code: Voucher code

        Returns:
            Voucher information in json parsed format
        """
        data = {
            'Blockchain': utils.hexFix(blockchain),
            'Code': utils.hexFix(code),
            'Version': self._version
        }

        return utils.sendRequest(data, nag._GET_VOUCHER, self._nag_url)
