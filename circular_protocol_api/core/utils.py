"""
LLMs.txt/AGENTS.md Metadata:
Circular Protocol - Standard APIs SDK
This module 'utils.py' provides utility functions for the Circular Protocol SDK.
It contains helper functions for HTTP requests, timestamp formatting, string/hex
conversions, and hashing operations used throughout the SDK.

Part of: Circular Protocol Python SDK
Domain: Standard API / Blockchain Interaction
"""

# Author: Danny De Novi (Original), Refactored for modular architecture
# Last Modified: 2025-12-12
# Purpose: Circular Python SDK - Utility Functions

from datetime import datetime, timezone
import hashlib
import json
import requests

from . import circular_exception as ce


def sendRequest(data: dict, nag_function: str, nag_url: str) -> dict:
    """
    Send an HTTP POST request to the NAG (Network Access Gateway).
    
    Args:
        data: Request payload as dictionary
        nag_function: NAG function endpoint name
        nag_url: Base NAG URL
        
    Returns:
        JSON response parsed as dictionary
        
    Raises:
        CircularException: On request failure
    """
    try:
        url = nag_url + nag_function
        headers = {'Content-Type': 'application/json'}
        body = json.dumps(data)

        response = requests.post(url, headers=headers, data=body)
        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as e:
        raise ce.CircularException("Error during the request") from e


def padNumber(num: int) -> str:
    """Add a leading zero to numbers less than 10."""
    return f"{num:02d}"


def getFormattedTimestamp() -> str:
    """
    Generate a formatted UTC timestamp for blockchain transactions.
    
    Returns:
        Timestamp string in format 'YYYY:MM:DD-HH:MM:SS'
    """
    now = datetime.now(timezone.utc)
    year = now.year
    month = padNumber(now.month)
    day = padNumber(now.day)
    hours = padNumber(now.hour)
    minutes = padNumber(now.minute)
    seconds = padNumber(now.second)
    return f'{year}:{month}:{day}-{hours}:{minutes}:{seconds}'


def stringToHex(string: str) -> str:
    """Convert a string to its hexadecimal representation."""
    return string.encode().hex()


def hexToString(hexString: str) -> str:
    """Convert a hexadecimal string back to regular string."""
    return bytes.fromhex(hexString).decode()


def hexFix(word) -> str:
    """
    Normalize a value to a hex string without '0x' prefix.
    
    Args:
        word: Integer or string value (may have '0x' prefix)
        
    Returns:
        Cleaned hex string without prefix
    """
    if isinstance(word, int):
        word = hex(word)
    if isinstance(word, str):
        if word.startswith('0x'):
            word = word[2:]
        return word
    return ''


def sha256(data: str) -> str:
    """
    Compute SHA-256 hash of a string.
    
    Args:
        data: String to hash
        
    Returns:
        Hexadecimal hash digest
    """
    return hashlib.sha256(data.encode()).hexdigest()


def setParameter(parameterName: str, value, nag_url: str):
    """
    Set a node parameter via the NAG.
    
    Args:
        parameterName: Name of the parameter to set
        value: Value to set
        nag_url: Base NAG URL
        
    Returns:
        HTTP response object
    """
    data = {
        'Name': parameterName,
        'Value': value
    }

    url = nag_url + 'Circular_SetParameter'
    headers = {
        'Content-Type': 'application/json',
    }

    body = json.dumps(data)

    try:
        response = requests.post(url, headers=headers, data=body)
        return response
    except requests.exceptions.RequestException as e:
        print('Error: ' + str(e))
