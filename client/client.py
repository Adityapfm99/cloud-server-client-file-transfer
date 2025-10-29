from flask import Flask, send_file
import os
import logging

app = Flask(__name__)

logging.basicConfig(level=logging.INFO, format='[CLIENT] %(levelname)s: %(message)s')
logger = logging.getLogger('client')

@app.route('/download', methods=['GET'])
def download_file():
    file_path = os.environ.get('CLIENT_FILE_PATH', '/path/to/your/100mbfile.dat')
    if not os.path.exists(file_path):
        logger.info(f"File not found: {file_path}")
        return 'File not found', 404
    logger.info(f"Serving file: {file_path}")
    return send_file(file_path, as_attachment=True)

if __name__ == '__main__':
    port = int(os.environ.get('CLIENT_PORT', 5001))
    logger.info(f"Starting client on 0.0.0.0:{port}")
    app.run(host='0.0.0.0', port=port)