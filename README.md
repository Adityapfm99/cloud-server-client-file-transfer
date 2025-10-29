# Cloud Server-Client File Transfer

## Overview
This project demonstrates a solution for a cloud-hosted server to download a file from any on-premise client (e.g., at a restaurant) that is not directly accessible from the public internet. Each client exposes a download endpoint, and the server can trigger and complete the download via a CLI command.

## Architecture Overview
```
+-------------------+         HTTP (Download)         +-------------------+
|   Server (Cloud)  | <----------------------------- |   Client (Local)  |
|                   |                                | (e.g., restaurant) |
| Run:              |                                | Run:              |
| server/server.py  |                                | client/client.py  |
+-------------------+                                +-------------------+
```
- The server can download files from any client that is online on the same network (or via VPN/port forwarding).
- Each client exposes a `/download` endpoint accessible by the server to fetch the file.

## Structure
- `client/client.py`: Flask app that exposes the file for download.
- `server/server.py`: Script to trigger and complete the download from a client.

## Prerequisites
- Python 3.7+
- `pip install flask requests`

## Usage

### 1. Start the Client
On each client machine, set the path to the file you want to share. For example, if your file is in a subfolder:

```bash
export CLIENT_FILE_PATH=~/Documents/Test/Upload/sample_100mb.txt
export CLIENT_PORT=5001  # Optional, default is 5001
python client/client.py
```

Or, for a generic path:

```bash
export CLIENT_FILE_PATH=/path/to/your/100mbfile.txt
python client/client.py
```

### 2. Download the File from the Server
On the server, run:

```bash
python server/server.py --client-host <CLIENT_IP> --client-port 5001 --save-path ./result_download.dat
```
Replace `<CLIENT_IP>` with the actual IP address of the client.

## Example Successful Output
When the download is successful, the server terminal will show:

```
Downloaded file from 192.168.0.4:5001 to /Users/yourname/Documents/result_download.txt
```

## Notes
- Ensure the server can reach the client’s IP and port (e.g., via VPN or port forwarding if needed).
- The client must be running for the server to download the file.
- The download is streamed for efficiency and to handle large files.

## Security
- For production, add authentication and encryption (e.g., HTTPS, API keys).

## Running Unit Tests
To run all unit tests for both client and server, execute the following command from the project root:

```bash
python -m unittest discover -s test
```

This will automatically discover and run all tests in the `test/` directory.

## License
MIT
# cloud-server-client-file-transfer
