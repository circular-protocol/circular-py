import sys
import os

# Add the current directory to sys.path
sys.path.append(os.getcwd())

try:
    from circular_protocol_api import CircularProtocolAPI
    api = CircularProtocolAPI()
    print("Successfully imported and instantiated CircularProtocolAPI")
except Exception as e:
    print(f"Error: {e}")
    sys.exit(1)
