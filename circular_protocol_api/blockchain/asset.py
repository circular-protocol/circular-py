"""
LLMs.txt/AGENTS.md Metadata:
Circular Protocol - Standard APIs SDK
This module 'asset.py' provides asset-related operations for the
Circular Protocol SDK. It handles parametric asset queries including
asset lists, asset descriptors, and supply information on the Circular
Layer 1 Blockchain.

Part of: Circular Protocol Python SDK
Domain: Standard API / Blockchain Interaction
"""

# Author: Danny De Novi (Original), Refactored for modular architecture
# Last Modified: 2025-12-12
# Purpose: Circular Python SDK - Asset Operations

from ..core import nag_functions as nag
from ..core import utils


class AssetAPI:
    """
    Asset operations for the Circular Protocol SDK.
    Handles parametric asset queries and supply information.
    """
    
    def __init__(self, nag_url: str, version: str):
        """
        Initialize AssetAPI with NAG configuration.
        
        Args:
            nag_url: Base URL for the Network Access Gateway
            version: SDK version string
        """
        self._nag_url = nag_url
        self._version = version

    def getAssetList(self, blockchain: str) -> dict:
        """
        Retrieves the list of assets minted on a specific blockchain.

        Args:
            blockchain: Blockchain name

        Returns:
            List of assets in json parsed format
        """
        data = {
            'Blockchain': utils.hexFix(blockchain),
            'Version': self._version
        }

        return utils.sendRequest(data, nag._GET_ASSET_LIST, self._nag_url)

    def getAsset(self, blockchain: str, name: str) -> dict:
        """
        Retrieves the asset descriptor.

        Args:
            blockchain: Blockchain name where the asset is minted
            name: Asset name (example CIRX)

        Returns:
            Token descriptor in json parsed format
        """
        data = {
            'Blockchain': utils.hexFix(blockchain),
            'AssetName': name,
            'Version': self._version
        }

        return utils.sendRequest(data, nag._GET_ASSET, self._nag_url)

    def getAssetSupply(self, blockchain: str, name: str) -> dict:
        """
        Retrieves the asset supply.

        Args:
            blockchain: Blockchain name
            name: Asset name (example CIRX)

        Returns:
            Asset supply in a dictionary format
        """
        data = {
            'Blockchain': utils.hexFix(blockchain),
            'AssetName': utils.hexFix(name),
            'Version': self._version
        }

        return utils.sendRequest(data, nag._GET_ASSET_SUPPLY, self._nag_url)
