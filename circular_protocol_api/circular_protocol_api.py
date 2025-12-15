"""
LLMs.txt/AGENTS.md Metadata:
Circular Protocol - Standard APIs SDK
This file, 'circular_protocol_api.py', defines the CircularProtocolAPI class,
which acts as the main non-breaking Facade for the Circular Protocol SDK.
It manages configuration and delegates all public method calls to its internal,
modular components (WalletAPI, ContractAPI, BlockchainAPI, etc.), ensuring
backward compatibility for external users interacting with the Circular Layer 1
Blockchain Protocol.

Part of: Circular Protocol Python SDK
Domain: Standard API / Blockchain Interaction
"""

# Author: Danny De Novi (Original), Refactored for modular architecture
# Last Modified: 2025-12-12
# Purpose: Circular Python SDK - Main Facade (Non-Breaking)

import json
import time

from .core import nag_functions as nag
from .core import utils

# Import modular implementation classes
from .wallet.wallet import WalletAPI
from .contract.contract import ContractAPI
from .blockchain.block import BlockchainAPI
from .blockchain.transaction import TransactionAPI
from .blockchain.asset import AssetAPI
from .blockchain.domain import DomainAPI
from .blockchain.voucher import VoucherAPI


class CircularProtocolAPI:
    """
    The main non-breaking Facade for the Circular Protocol SDK.
    All public methods delegate their logic to internal, modular classes.
    
    This class preserves 100% backward compatibility with the original API.
    All method signatures remain unchanged from version 1.0.8.
    """

    # Private attributes (retained from original)
    __version__ = '1.0.8'
    __NAG_URL__ = 'https://nag.circularlabs.io/NAG.php?cep='
    __NAG_KEY__ = ''
    __lastError__ = ''

    def __init__(self):
        # Initialize modular delegates with current configuration
        self._wallet_api = WalletAPI(self.__NAG_URL__, self.__version__)
        self._contract_api = ContractAPI(self.__NAG_URL__, self.__version__)
        self._blockchain_api = BlockchainAPI(self.__NAG_URL__, self.__version__)
        self._transaction_api = TransactionAPI(self.__NAG_URL__, self.__version__)
        self._asset_api = AssetAPI(self.__NAG_URL__, self.__version__)
        self._domain_api = DomainAPI(self.__NAG_URL__, self.__version__)
        self._voucher_api = VoucherAPI(self.__NAG_URL__, self.__version__)

    def _update_delegates_url(self, url: str):
        """Propagate URL change to all delegates."""
        for delegate in [
            self._wallet_api, self._contract_api, self._blockchain_api,
            self._transaction_api, self._asset_api, self._domain_api,
            self._voucher_api
        ]:
            delegate._nag_url = url

    ######## NAG GETTERS AND SETTERS (Kept in Facade for state management) ########
    
    def setNAGKey(self, key):
        self.__NAG_KEY__ = key

    def setNAGURL(self, url):
        self.__NAG_URL__ = url
        self._update_delegates_url(url)

    def getNAGKey(self):
        return self.__NAG_KEY__
    
    def getNAGURL(self):
        return self.__NAG_URL__

    def getError(self):
        return self.__lastError__
    
    def getVersion(self):
        return self.__version__

    ################################ SMART CONTRACT (Delegated) ########################################

    def testContract(self, blockchain, sender, project):
        """
        Test the execution of a smart contract
        
        Args:
            blockchain: Blockchain name
            sender: Developer's wallet address
            project: Hyper Code Light Smart Contract Project
            
        Returns:
            returns the response of the smart contract
        """
        return self._contract_api.testContract(blockchain, sender, project)

    def callContract(self, blockchain, sender, address, request):
        """
        Local Smart Contract Call
        
        Args:
            blockchain: Blockchain name
            sender: caller wallet address
            address: contract address
            request: smart contract local endpoint

        Returns:
            returns the response of the smart contract
        """
        return self._contract_api.callContract(blockchain, sender, address, request)

    ################################ WALLET FUNCTIONS (Delegated) ########################################

    def checkWallet(self, blockchain, address):
        """
        Check if a wallet is registered on the blockchain

        Args:
            blockchain: Blockchain name
            address: Wallet address

        Returns:
            The wallet status in json parsed format
        """
        return self._wallet_api.checkWallet(blockchain, address)

    def getWallet(self, blockchain, address):
        """
        Retrieves a wallet information

        Args:
            blockchain: Blockchain name
            address: Wallet address

        Returns:
            Wallet information in json parsed format
        """
        return self._wallet_api.getWallet(blockchain, address)

    def getWalletBalance(self, blockchain, address, asset):
        """
        Retrieves the wallet balance

        Args:
            blockchain: Blockchain name
            address: Wallet address
            asset: Asset name (example CIRX)

        Returns:
            Wallet balance and a description in list format
        """
        return self._wallet_api.getWalletBalance(blockchain, address, asset)

    def getWalletNonce(self, blockchain, address):
        """
        Retrieves the wallet nonce
        
        Args:
            blockchain: Blockchain name
            address: Wallet address
            
        Returns:
            Wallet nonce in a dictionary format
        """
        return self._wallet_api.getWalletNonce(blockchain, address)

    def registerWallet(self, blockchain, publicKey):
        """
        Register a wallet on a desired blockchain
        The same wallet can be registered on multiple blockchains

        Args:
            blockchain: Blockchain name
            publicKey: Wallet public key

        Returns:
            Transaction ID
        """
        return self._wallet_api.registerWallet(blockchain, publicKey, self._transaction_api)

    ######################################## DOMAINS MANAGEMENT (Delegated) ########################################

    def getDomain(self, blockchain, name):
        """
        Resolves the domain name returning the wallet address associated to the domain name

        Args:
            blockchain: Blockchain name
            name: Domain name

        Returns:
            Wallet address associated to the domain name
        """
        return self._domain_api.getDomain(blockchain, name)

    ######################################## PARAMETRIC ASSETS MANAGEMENT (Delegated) ########################################

    def getAssetList(self, blockchain):
        """
        Retrieves the list of assets minted on a specific blockchain

        Args:
            blockchain: Blockchain name

        Returns:
            List of assets in json parsed format
        """
        return self._asset_api.getAssetList(blockchain)

    def getAsset(self, blockchain, name: str):
        """
        Retrieves the asset descriptor

        Args:
            blockchain: Blockchain name where the asset is minted
            name: Asset name (example CIRX)

        Returns:
            Token descriptor in json parsed format
        """
        return self._asset_api.getAsset(blockchain, name)

    def getAssetSupply(self, blockchain, name):
        """
        Retrieves the asset supply

        Args:
            blockchain: Blockchain name
            name: Asset name (example CIRX)

        Returns:
            Asset supply in a dictionary format
        """
        return self._asset_api.getAssetSupply(blockchain, name)

    ######################################## VOUCHERS MANAGEMENT (Delegated) ########################################

    def getVoucher(self, blockchain, code: str):
        """
        Retrieves the voucher information

        Args:
            blockchain: Blockchain name
            code: Voucher code

        Returns:
            Voucher information in json parsed format
        """
        return self._voucher_api.getVoucher(blockchain, code)

    ######################################## BLOCKS MANAGEMENT (Delegated) ########################################

    def getBlockRange(self, blockchain, start, end):
        """
        Retrieves all blocks in a specified range
        
        Args:
            blockchain: Blockchain name
            start: Start block number
            end: End block number. If end = 0 then start is the number of blocks from the last one minted
            
        Returns:
            List of blocks in json parsed format
        """
        return self._blockchain_api.getBlockRange(blockchain, start, end)

    def getBlock(self, blockchain, number):
        """
        Retrieves a block

        Args:
            blockchain: Blockchain name
            number: Block number

        Returns:
            Block information in json parsed format
        """
        return self._blockchain_api.getBlock(blockchain, number)

    def getBlockCount(self, blockchain):
        """
        Retrieves the number of blocks minted on a blockchain
        
        Args:
            blockchain: Blockchain name
            
        Returns:
            Number of blocks minted
        """
        return self._blockchain_api.getBlockCount(blockchain)

    ######################################## ANALYTICS (Delegated) ########################################

    def getAnalytics(self, blockchain):
        """
        Retrieves the blockchain analytics

        Args:
            blockchain: Blockchain name

        Returns:
            Blockchain analytics in dictionary format
        """
        return self._blockchain_api.getAnalytics(blockchain)

    def getBlockchains(self):
        """
        Retrieves the list of blockchains available on the network
        """
        return self._blockchain_api.getBlockchains()

    ######################################## TRANSACTIONS (Delegated) ########################################

    def getPendingTransaction(self, blockchain, TxID):
        """
        Retrieves a pending transaction
        
        Args:
            blockchain: Blockchain name
            TxID: Transaction ID 

        Returns:
            Transaction information in a dictionary format
        """
        return self._transaction_api.getPendingTransaction(blockchain, TxID)

    def getTransactionByID(self, blockchain, TxID, start, end):
        """
        Searches a transaction by its ID

        Args:
            blockchain: Blockchain name
            TxID: Transaction ID
            Start: Start block number
            End: End block number. If end = 0 then start is the number of blocks from the last one minted

        Returns:
            Transaction information in a dictionary format
        """
        return self._transaction_api.getTransactionByID(blockchain, TxID, start, end)

    def getTransactionByNode(self, blockchain, nodeId, start, end):
        """
        Searches all transactions broadcasted by a specific node

        Args:
            blockchain: Blockchain name
            nodeId: Node ID
            start: Start block number
            end: End block number. If end = 0 then start is the number of blocks from the last one minted

        Returns:
            List of transactions in a list of dictionaries list[dict]
        """
        return self._transaction_api.getTransactionByNode(blockchain, nodeId, start, end)

    def getTransactionsByAddress(self, blockchain, address, start, end):
        """
        Searches all transactions involving a specified address

        Args:
            blockchain: Blockchain name
            address: Wallet address
            start: Start block number
            end: End block number

        Returns:
            List of transactions in a list of dictionaries list[dict] 
        """
        return self._transaction_api.getTransactionsByAddress(blockchain, address, start, end)

    def getTransactionByDate(self, blockchain, address, startDate, endDate):
        """
        Searches all transactions involving a specified address in a specified timeframe

        Args:
            blockchain: Blockchain name
            address: Wallet address
            startDate: Start date
            endDate: End date

        Returns:
            List of transactions in a list of dictionaries list[dict] 
        """
        return self._transaction_api.getTransactionByDate(blockchain, address, startDate, endDate)

    def sendTransaction(self, id, sender, to, timestamp, type, payload, nonce, signature, blockchain):
        """
        Sends a transaction to a desired blockchain

        Args:
            id: Transaction ID
            sender: Wallet address
            to: Destination wallet address
            timestamp: Transaction timestamp
            type: Transaction type
            payload: Transaction payload
            nonce: Transaction nonce
            signature: Transaction signature
            blockchain: Blockchain name

        Returns:
            Transaction ID
        """
        return self._transaction_api.sendTransaction(
            id, sender, to, timestamp, type, payload, nonce, signature, blockchain
        )

    def getTransactionOutcome(self, Blockchain, TxID, timeoutSec, intervalSec=10):
        """
        Recursive transaction finality polling

        Args:
            Blockchain: Blockchain name
            TxID: Transaction ID
            intervalSec: Polling interval in seconds
            timeoutSec: Timeout in seconds

        Returns:
            Transaction outcome
        """
        return self._transaction_api.getTransactionOutcome(Blockchain, TxID, timeoutSec, intervalSec)
