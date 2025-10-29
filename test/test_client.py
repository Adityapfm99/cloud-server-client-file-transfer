import unittest
import os
import logging
import warnings

warnings.filterwarnings("ignore", category=ResourceWarning)

from flask import Flask
from client.client import app

logging.basicConfig(level=logging.INFO, format='[CLIENT TEST] %(levelname)s: %(message)s')
logger = logging.getLogger('client_test')

class ClientDownloadTestCase(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        # Create a temporary file to serve
        self.test_file_path = '/tmp/test_file.txt'
        with open(self.test_file_path, 'w') as f:
            f.write('test content')
        os.environ['CLIENT_FILE_PATH'] = self.test_file_path

    def tearDown(self):
        if os.path.exists(self.test_file_path):
            os.remove(self.test_file_path)

    def test_download_success(self):
        response = self.app.get('/download')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data, b'test content')
        self.assertIn('attachment', response.headers.get('Content-Disposition', ''))
        logger.info("test_download_success: PASSED - File downloaded successfully and content matches.")

    def test_download_file_not_found(self):
        os.environ['CLIENT_FILE_PATH'] = '/tmp/nonexistent.txt'
        response = self.app.get('/download')
        self.assertEqual(response.status_code, 404)
        logger.info("test_download_file_not_found: PASSED - 404 returned for missing file.")

if __name__ == '__main__':
    unittest.main()
