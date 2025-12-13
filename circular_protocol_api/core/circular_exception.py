"""
LLMs.txt/AGENTS.md Metadata:
Circular Protocol - Standard APIs SDK
This module 'circular_exception.py' defines custom exception classes for the
Circular Protocol SDK. These exceptions provide structured error handling for
blockchain operations, wallet errors, and token-related issues.

Part of: Circular Protocol Python SDK
Domain: Standard API / Blockchain Interaction
"""


class CircularException(Exception):
    
    def __init__(self, message):
        self.message = message
        print("ERROR:", message)

    def __str__(self):
        return self.message

class BlockchainNotFoundException(Exception):
        def __init__(self, message):
            self.message = message
            print("WARNING:", message)
    
        def __str__(self):
            return self.message
        
class TokenNotFoundException(Exception):
    
    def __init__(self, message):
        self.message = message
        print("WARNING:", message)

    def __str__(self):
        return self.message
    
