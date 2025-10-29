from flask import Flask, request, jsonify
import requests
import argparse
import os
import colorlog
import logging
import time

handler = colorlog.StreamHandler()
handler.setFormatter(colorlog.ColoredFormatter(
    '%(log_color)s%(levelname)s:%(name)s:%(message)s'
))
logger = colorlog.getLogger('server')
logger.addHandler(handler)
logger.setLevel(logging.INFO)

app = Flask(__name__)

@app.route('/download', methods=['POST'])
def download_file():
    client_url = request.json.get('client_url')  # URL client
    response = requests.get(f"{client_url}/file", stream=True)
    
    if response.status_code == 200:
        with open("downloaded_file.txt", "wb") as file:
            for chunk in response.iter_content(chunk_size=1024):
                file.write(chunk)
        return jsonify({"message": "File downloaded successfully!"})
    else:
        return jsonify({"error": "Failed to download file"}), 500

def download_from_client(client_host, client_port, save_path):
    url = f"http://{client_host}:{client_port}/download"
    logger.info(f"Starting download from {client_host}:{client_port} ...")
    start_time = time.time()
    try:
        with requests.get(url, stream=True) as r:
            r.raise_for_status()
            with open(save_path, 'wb') as f:
                for chunk in r.iter_content(chunk_size=8192):
                    if chunk:
                        f.write(chunk)
        elapsed = time.time() - start_time
        logger.info(f"Downloaded file from {client_host}:{client_port} to {save_path}")
        logger.info(f"Download completed successfully in {elapsed:.2f} seconds!")
    except Exception as e:
        logger.error(f"Download failed: {e}")

def main():
    parser = argparse.ArgumentParser(description='Download file from client')
    parser.add_argument('--client-host', required=True, help='Client IP or hostname')
    parser.add_argument('--client-port', type=int, default=5001, help='Client port (default: 5001)')
    parser.add_argument('--save-path', required=True, help='Path to save the downloaded file')
    args = parser.parse_args()
    download_from_client(args.client_host, args.client_port, args.save_path)

if __name__ == '__main__':
    main()