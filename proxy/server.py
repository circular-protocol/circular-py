import http.server
import socketserver
import json
import sys
import os
import urllib.parse

# Add parent directory to path to import SDK
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from circular_protocol_api.circular_protocol_api import CircularProtocolAPI

PORT = 5000

# Initialize SDK
client = CircularProtocolAPI()

class SDKAdapterHandler(http.server.BaseHTTPRequestHandler):
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

    def do_POST(self):
        # Extract CEP action from query parameter
        parsed_url = urllib.parse.urlparse(self.path)
        query_params = urllib.parse.parse_qs(parsed_url.query)
        cep = query_params.get('cep', [''])[0]

        if not cep:
            self.send_error(400, "Missing 'cep' query parameter")
            return

        # Read and parse JSON body
        content_length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(content_length)
        
        try:
            args = json.loads(body)
        except json.JSONDecodeError:
            self.send_error(400, "Invalid JSON body")
            return

        result = None
        try:
            if cep == 'Circular_CheckWallet_':
                result = client.checkWallet(args['Blockchain'], args['Address'])
            elif cep == 'Circular_GetWallet_':
                result = client.getWallet(args['Blockchain'], args['Address'])
            elif cep == 'Circular_GetWalletNonce_':
                result = client.getWalletNonce(args['Blockchain'], args['Address'])
            elif cep == 'Circular_GetLatestTransactions_':
                # Note: Python SDK doesn't seem to have getLatestTransactions in the facade, 
                # checking WalletAPI directly or if it was missed.
                # Re-checking facade... it has getLatestTransactions (plural) in WalletAPI but facade wrapper?
                # The facade has getLatestTransactions? No, I don't see it in the facade file I read.
                # Wait, I missed it? Let me check the file content again.
                # I see getWallet, getWalletBalance, getWalletNonce, checkWallet, registerWallet.
                # I DO NOT see getLatestTransactions in the facade I read (lines 121-189).
                # I will try to call it on wallet_api directly if missing, or maybe I missed it.
                # Actually, let's look at line 52: self._wallet_api = WalletAPI(...)
                # I can access client._wallet_api.getLatestTransactions if needed.
                # But wait, let's assume it might be there or I should use _wallet_api.
                result = client._wallet_api.getLatestTransactions(args['Blockchain'], args['Address'])
            elif cep == 'Circular_GetWalletBalance_':
                result = client.getWalletBalance(args['Blockchain'], args['Address'], args['Asset'])
            elif cep == 'Circular_AddTransaction_':
                result = client.sendTransaction(
                    args['ID'], args['From'], args['To'], args['Timestamp'],
                    args['Type'], args['Payload'], args['Nonce'], args['Signature'],
                    args['Blockchain']
                )
            elif cep == 'Circular_GetBlock_':
                result = client.getBlock(args['Blockchain'], int(args['BlockNumber']))
            elif cep == 'Circular_GetBlockHeight_':
                result = client.getBlockCount(args['Blockchain'])
            elif cep == 'Circular_GetBlockRange_':
                result = client.getBlockRange(args['Blockchain'], int(args['Start']), int(args['End']))
            elif cep == 'Circular_GetAssetList_':
                result = client.getAssetList(args['Blockchain'])
            elif cep == 'Circular_GetAsset_':
                result = client.getAsset(args['Blockchain'], args['AssetName'])
            elif cep == 'Circular_GetAssetSupply_':
                result = client.getAssetSupply(args['Blockchain'], args['AssetName'])
            elif cep == 'Circular_ResolveDomain_':
                result = client.getDomain(args['Blockchain'], args['Domain'])
            elif cep == 'Circular_GetVoucher_':
                result = client.getVoucher(args['Blockchain'], args['Code'])
            elif cep == 'Circular_GetAnalytics_':
                result = client.getAnalytics(args['Blockchain'])
            elif cep == 'Circular_GetPendingTransaction_':
                result = client.getPendingTransaction(args['Blockchain'], args['ID'])
            elif cep == 'Circular_GetTransactionbyID_':
                result = client.getTransactionByID(args['Blockchain'], args['ID'], int(args['Start']), int(args['End']))
            elif cep == 'Circular_GetTransactionbyNode_':
                result = client.getTransactionByNode(args['Blockchain'], args['NodeID'], int(args['Start']), int(args['End']))
            elif cep == 'Circular_GetTransactionbyAddress_':
                # Python SDK uses plural getTransactionsByAddress
                result = client.getTransactionsByAddress(args['Blockchain'], args['Address'], int(args['Start']), int(args['End']))
            elif cep == 'Circular_GetTransactionbyDate_':
                result = client.getTransactionByDate(args['Blockchain'], args['Address'], args['StartDate'], args['EndDate'])
            elif cep == 'Circular_TestContract_':
                result = client.testContract(args['Blockchain'], args['From'], args['Project'])
            elif cep == 'Circular_CallContract_':
                result = client.callContract(args['Blockchain'], args['From'], args['Address'], args['Request'])
            else:
                self.send_error(400, f"Unknown action: {cep}")
                return

            # Send response
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            # Convert result to JSON string
            # Some SDK methods might return a string (already JSON) or a dict.
            # We need to handle both.
            if isinstance(result, (dict, list)):
                self.wfile.write(json.dumps(result).encode())
            elif isinstance(result, str):
                 # Try to see if it's valid JSON, if so send as is, else encode as string
                try:
                    json.loads(result)
                    self.wfile.write(result.encode())
                except ValueError:
                    self.wfile.write(json.dumps(result).encode())
            else:
                self.wfile.write(json.dumps(result).encode())

        except Exception as e:
            self.send_error(500, str(e))

if __name__ == "__main__":
    with socketserver.TCPServer(("", PORT), SDKAdapterHandler) as httpd:
        print(f"Python SDK Adapter listening on port {PORT}")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass
