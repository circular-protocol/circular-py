"""
LLMs.txt/AGENTS.md Metadata:
Circular Protocol - Standard APIs SDK
This module 'transaction.py' provides transaction-related operations for the
Circular Protocol SDK. It handles sending transactions, querying transactions by
various criteria (ID, address, node, date), and polling for transaction outcomes
on the Circular Layer 1 Blockchain.

Part of: Circular Protocol Python SDK
Domain: Standard API / Blockchain Interaction
"""

# Author: Danny De Novi (Original), Refactored for modular architecture
# Last Modified: 2025-12-12
# Purpose: Circular Python SDK - Transaction Operations

import time
from datetime import datetime

from ..core import nag_functions as nag
from ..core import utils


class TransactionAPI:
    """
    Transaction operations for the Circular Protocol SDK.
    Handles sending and querying transactions on the blockchain.
    """
    
    def __init__(self, nag_url: str, version: str):
        """
        Initialize TransactionAPI with NAG configuration.
        
        Args:
            nag_url: Base URL for the Network Access Gateway
            version: SDK version string
        """
        self._nag_url = nag_url
        self._version = version

    def getPendingTransaction(self, blockchain: str, TxID: str) -> dict:
        """
        Retrieves a pending transaction.
        
        Args:
            blockchain: Blockchain name
            TxID: Transaction ID 

        Returns:
            Transaction information in a dictionary format
        """
        data = {
            'Blockchain': utils.hexFix(blockchain),
            'ID': utils.hexFix(TxID),
            'Version': self._version
        }

        return utils.sendRequest(data, nag._GET_PENDING_TRANSACTION, self._nag_url)

    def getTransactionByID(self, blockchain: str, TxID: str, start: int, end: int) -> dict:
        """
        Searches a transaction by its ID.

        Args:
            blockchain: Blockchain name
            TxID: Transaction ID
            start: Start block number
            end: End block number. If end = 0 then start is the number of blocks from the last one minted

        Returns:
            Transaction information in a dictionary format
        """
        data = {
            'Blockchain': utils.hexFix(blockchain),
            'ID': utils.hexFix(TxID),
            'Start': start,
            'End': end,
            'Version': self._version
        }

        return utils.sendRequest(data, nag._GET_TRANSACTION_BY_ID, self._nag_url)

    def getTransactionByNode(self, blockchain: str, nodeId: str, start: int, end: int) -> dict:
        """
        Searches all transactions broadcasted by a specific node.

        Args:
            blockchain: Blockchain name
            nodeId: Node ID
            start: Start block number
            end: End block number. If end = 0 then start is the number of blocks from the last one minted

        Returns:
            List of transactions in a list of dictionaries list[dict]
        """
        data = {
            'Blockchain': utils.hexFix(blockchain),
            'NodeID': utils.hexFix(nodeId),
            'Start': start,
            'End': end,
            'Version': self._version
        }

        return utils.sendRequest(data, nag._GET_TRANSACTION_BY_NODE, self._nag_url)

    def getTransactionsByAddress(self, blockchain: str, address: str, start: int, end: int) -> dict:
        """
        Searches all transactions involving a specified address.

        Args:
            blockchain: Blockchain name
            address: Wallet address
            start: Start block number
            end: End block number

        Returns:
            List of transactions in a list of dictionaries list[dict]
        """
        data = {
            'Blockchain': utils.hexFix(blockchain),
            'Address': utils.hexFix(address),
            'Start': start,
            'End': end,
            'Version': self._version
        }

        return utils.sendRequest(data, nag._GET_TRANSACTIONS_BY_ADDRESS, self._nag_url)

    def getTransactionByDate(self, blockchain: str, address: str, startDate: str, endDate: str) -> dict:
        """
        Searches all transactions involving a specified address in a specified timeframe.

        Args:
            blockchain: Blockchain name
            address: Wallet address
            startDate: Start date
            endDate: End date

        Returns:
            List of transactions in a list of dictionaries list[dict]
        """
        data = {
            'Blockchain': utils.hexFix(blockchain),
            'Address': utils.hexFix(address),
            'StartDate': startDate,
            'EndDate': endDate,
            'Version': self._version
        }

        return utils.sendRequest(data, nag._GET_TRANSACTION_BY_DATE, self._nag_url)

    def sendTransaction(self, id: str, sender: str, to: str, timestamp: str,
                        type: str, payload: str, nonce: str, signature: str,
                        blockchain: str) -> dict:
        """
        Sends a transaction to a desired blockchain.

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
        data = {
            'ID': utils.hexFix(id),
            'From': utils.hexFix(sender),
            'To': utils.hexFix(to),
            'Timestamp': timestamp,
            'Type': type,
            'Payload': utils.hexFix(payload),
            'Nonce': nonce,
            'Signature': utils.hexFix(signature),
            'Blockchain': utils.hexFix(blockchain),
            'Version': self._version
        }

        return utils.sendRequest(data, nag._SEND_TRANSACTION, self._nag_url)

    def getTransactionOutcome(self, blockchain: str, TxID: str,
                               timeoutSec: int, intervalSec: int = 10) -> dict:
        """
        Recursive transaction finality polling.

        Args:
            blockchain: Blockchain name
            TxID: Transaction ID
            timeoutSec: Timeout in seconds
            intervalSec: Polling interval in seconds

        Returns:
            Transaction outcome
        """
        startTime = datetime.now()

        def checkTransaction():
            elapsedTime = datetime.now() - startTime
            print('Checking transaction...', elapsedTime, timeoutSec)

            if elapsedTime.total_seconds() > timeoutSec:
                print('Timeout exceeded')
                raise TimeoutError('Timeout exceeded')

            data = self.getTransactionByID(blockchain, TxID, 0, 10)
            if (data['Result'] == 200 and 
                data['Response'] != 'Transaction Not Found' and 
                data['Response']['Status'] != 'Pending'):
                return data
            else:
                print('Transaction not yet confirmed or not found, polling again...')
                time.sleep(intervalSec)
                return checkTransaction()

        return checkTransaction()
