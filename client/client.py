from flask import Flask, send_file
import os

app = Flask(__name__)

FILE_PATH = os.environ.get('CLIENT_FILE_PATH', '/path/to/your/100mbfile.txt')

@app.route('/download', methods=['GET'])
def download_file():
    if not os.path.exists(FILE_PATH):
        return 'File not found', 404
    return send_file(FILE_PATH, as_attachment=True)

if __name__ == '__main__':
    # Listen on all interfaces, port 5001 by default
    port = int(os.environ.get('CLIENT_PORT', 5001))
    app.run(host='0.0.0.0', port=port)