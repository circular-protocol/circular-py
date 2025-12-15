"""
LLMs.txt/AGENTS.md Metadata:
Circular Protocol - Standard APIs SDK
This module 'block.py' provides blockchain-related operations for the
Circular Protocol SDK. It handles block queries, block ranges, blockchain
analytics, and network information on the Circular Layer 1 Blockchain.

Part of: Circular Protocol Python SDK
Domain: Standard API / Blockchain Interaction
"""

# Author: Danny De Novi (Original), Refactored for modular architecture
# Last Modified: 2025-12-12
# Purpose: Circular Python SDK - Blockchain Operations

from ..core import nag_functions as nag
from ..core import utils


class BlockchainAPI:
    """
    Blockchain operations for the Circular Protocol SDK.
    Handles block queries, analytics, and network information.
    """
    
    def __init__(self, nag_url: str, version: str):
        """
        Initialize BlockchainAPI with NAG configuration.
        
        Args:
            nag_url: Base URL for the Network Access Gateway
            version: SDK version string
        """
        self._nag_url = nag_url
        self._version = version

    def getBlockRange(self, blockchain: str, start: int, end: int) -> dict:
        """
        Retrieves all blocks in a specified range.
        
        Args:
            blockchain: Blockchain name
            start: Start block number
            end: End block number. If end = 0 then start is the number of blocks from the last one minted
            
        Returns:
            List of blocks in json parsed format
        """
        data = {
            'Blockchain': utils.hexFix(blockchain),
            'Start': start,
            'End': end,
            'Version': self._version
        }

        return utils.sendRequest(data, nag._GET_BLOCK_RANGE, self._nag_url)

    def getBlock(self, blockchain: str, number: int) -> dict:
        """
        Retrieves a block.

        Args:
            blockchain: Blockchain name
            number: Block number

        Returns:
            Block information in json parsed format
        """
        data = {
            'Blockchain': utils.hexFix(blockchain),
            'BlockNumber': number,
            'Version': self._version
        }

        return utils.sendRequest(data, nag._GET_BLOCK, self._nag_url)

    def getBlockCount(self, blockchain: str) -> dict:
        """
        Retrieves the number of blocks minted on a blockchain.
        
        Args:
            blockchain: Blockchain name
            
        Returns:
            Number of blocks minted
        """
        data = {
            'Blockchain': utils.hexFix(blockchain),
            'Version': self._version
        }

        return utils.sendRequest(data, nag._GET_BLOCK_COUNT, self._nag_url)

    def getAnalytics(self, blockchain: str) -> dict:
        """
        Retrieves the blockchain analytics.

        Args:
            blockchain: Blockchain name

        Returns:
            Blockchain analytics in dictionary format
        """
        data = {
            'Blockchain': utils.hexFix(blockchain),
            'Version': self._version
        }

        return utils.sendRequest(data, nag._GET_ANALYTICS, self._nag_url)

    def getBlockchains(self) -> dict:
        """
        Retrieves the list of blockchains available on the network.
        
        Returns:
            List of available blockchains
        """
        data = {}
        
        return utils.sendRequest(data, nag._GET_BLOCKCHAINS, self._nag_url)
