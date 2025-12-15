"""
LLMs.txt/AGENTS.md Metadata:
Circular Protocol - Standard APIs SDK
This module 'wallet.py' provides wallet-related operations for the
Circular Protocol SDK. It handles wallet registration, balance queries,
nonce retrieval, and wallet status checks on the Circular Layer 1 Blockchain.

Part of: Circular Protocol Python SDK
Domain: Standard API / Blockchain Interaction
"""

# Author: Danny De Novi (Original), Refactored for modular architecture
# Last Modified: 2025-12-12
# Purpose: Circular Python SDK - Wallet Operations

import json

from ..core import nag_functions as nag
from ..core import utils


class WalletAPI:
    """
    Wallet operations for the Circular Protocol SDK.
    Handles wallet registration, balance, nonce, and status queries.
    """
    
    def __init__(self, nag_url: str, version: str):
        """
        Initialize WalletAPI with NAG configuration.
        
        Args:
            nag_url: Base URL for the Network Access Gateway
            version: SDK version string
        """
        self._nag_url = nag_url
        self._version = version

    def checkWallet(self, blockchain: str, address: str) -> dict:
        """
        Check if a wallet is registered on the blockchain.

        Args:
            blockchain: Blockchain name
            address: Wallet address

        Returns:
            The wallet status in json parsed format
        """
        data = {
            'Blockchain': utils.hexFix(blockchain),
            'Address': utils.hexFix(address),
            'Version': self._version
        }
        
        return utils.sendRequest(data, nag._CHECK_WALLET, self._nag_url)

    def getWallet(self, blockchain: str, address: str) -> dict:
        """
        Retrieves a wallet information.

        Args:
            blockchain: Blockchain name
            address: Wallet address

        Returns:
            Wallet information in json parsed format
        """
        data = {
            'Blockchain': utils.hexFix(blockchain),
            'Address': utils.hexFix(address),
            'Version': self._version
        }

        return utils.sendRequest(data, nag._GET_WALLET, self._nag_url)

    def getWalletBalance(self, blockchain: str, address: str, asset: str) -> dict:
        """
        Retrieves the wallet balance.

        Args:
            blockchain: Blockchain name
            address: Wallet address
            asset: Asset name (example CIRX)

        Returns:
            Wallet balance and a description in list format
        """
        data = {
            'Blockchain': utils.hexFix(blockchain),
            'Address': utils.hexFix(address),
            'Asset': utils.hexFix(asset),
            'Version': self._version
        }

        return utils.sendRequest(data, nag._GET_WALLET_BALANCE, self._nag_url)

    def getWalletNonce(self, blockchain: str, address: str) -> dict:
        """
        Retrieves the wallet nonce.
        
        Args:
            blockchain: Blockchain name
            address: Wallet address
            
        Returns:
            Wallet nonce in a dictionary format
        """
        data = {
            'Blockchain': utils.hexFix(blockchain),
            'Address': utils.hexFix(address),
            'Version': self._version
        }

        return utils.sendRequest(data, nag._GET_WALLET_NONCE, self._nag_url)

    def registerWallet(self, blockchain: str, publicKey: str, transaction_api) -> dict:
        """
        Register a wallet on a desired blockchain.
        The same wallet can be registered on multiple blockchains.

        Args:
            blockchain: Blockchain name
            publicKey: Wallet public key
            transaction_api: TransactionAPI instance for sending the transaction

        Returns:
            Transaction ID
        """
        blockchain = utils.hexFix(blockchain)
        publicKey = utils.hexFix(publicKey)

        sender = utils.sha256(publicKey)
        to = sender
        nonce = '0'
        tx_type = 'C_TYPE_REGISTERWALLET'
        payloadObj = {
            "Action": "CP_REGISTERWALLET",
            "PublicKey": publicKey,
        }
        
        jsonStr = json.dumps(payloadObj)
        payload = jsonStr.encode().hex()
        timestamp = utils.getFormattedTimestamp()
        dataToHash = blockchain + sender + to + payload + nonce + timestamp

        tx_id = utils.sha256(dataToHash)
        signature = ""

        return transaction_api.sendTransaction(
            tx_id, sender, to, timestamp, tx_type, payload, nonce, signature, blockchain
        )
