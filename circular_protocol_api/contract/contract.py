"""
LLMs.txt/AGENTS.md Metadata:
Circular Protocol - Standard APIs SDK
This module 'contract.py' provides smart contract operations for the
Circular Protocol SDK. It handles testing and calling Hyper Code Light
smart contracts on the Circular Layer 1 Blockchain.

Part of: Circular Protocol Python SDK
Domain: Standard API / Blockchain Interaction
"""

# Author: Danny De Novi (Original), Refactored for modular architecture
# Last Modified: 2025-12-12
# Purpose: Circular Python SDK - Smart Contract Operations

from ..core import nag_functions as nag
from ..core import utils


class ContractAPI:
    """
    Smart contract operations for the Circular Protocol SDK.
    Handles testing and calling Hyper Code Light smart contracts.
    """
    
    def __init__(self, nag_url: str, version: str):
        """
        Initialize ContractAPI with NAG configuration.
        
        Args:
            nag_url: Base URL for the Network Access Gateway
            version: SDK version string
        """
        self._nag_url = nag_url
        self._version = version

    def testContract(self, blockchain: str, sender: str, project: str) -> dict:
        """
        Test the execution of a smart contract.
        
        Args:
            blockchain: Blockchain name
            sender: Developer's wallet address
            project: Hyper Code Light Smart Contract Project
            
        Returns:
            The response of the smart contract
        """
        data = {
            'Blockchain': utils.hexFix(blockchain),
            'From': utils.hexFix(sender),
            'Timestamp': utils.getFormattedTimestamp(),
            'Project': utils.hexFix(project),
            'Version': self._version
        }

        return utils.sendRequest(data, nag._TEST_CONTRACT, self._nag_url)

    def callContract(self, blockchain: str, sender: str, address: str, request: str) -> dict:
        """
        Local Smart Contract Call.
        
        Args:
            blockchain: Blockchain name
            sender: Caller wallet address
            address: Contract address
            request: Smart contract local endpoint

        Returns:
            The response of the smart contract
        """
        data = {
            'Blockchain': utils.hexFix(blockchain),
            'From': utils.hexFix(sender),
            'Address': utils.hexFix(address),
            'Request': utils.stringToHex(request),
            'Timestamp': utils.getFormattedTimestamp(),
            'Version': self._version
        }

        return utils.sendRequest(data, nag._CALL_CONTRACT, self._nag_url)
