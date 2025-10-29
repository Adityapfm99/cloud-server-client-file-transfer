import unittest
from unittest.mock import patch, MagicMock
import os
import sys
import logging
import warnings
warnings.filterwarnings("ignore", category=ResourceWarning)
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../server')))
import server

logging.basicConfig(level=logging.INFO, format='[SERVER TEST] %(levelname)s: %(message)s')
logger = logging.getLogger('server_test')

class ServerDownloadTestCase(unittest.TestCase):
    @patch('server.requests.get')
    def test_download_from_client_success(self, mock_get):
        # Mock response object
        mock_response = MagicMock()
        mock_response.__enter__.return_value = mock_response
        mock_response.iter_content = lambda chunk_size: [b'data1', b'data2']
        mock_response.status_code = 200
        mock_response.raise_for_status = lambda: None
        mock_get.return_value = mock_response

        save_path = '/tmp/test_result_download.txt'
        if os.path.exists(save_path):
            os.remove(save_path)
        server.download_from_client('127.0.0.1', 5001, save_path)
        self.assertTrue(os.path.exists(save_path))
        with open(save_path, 'rb') as f:
            content = f.read()
        self.assertEqual(content, b'data1data2')
        os.remove(save_path)
        logger.info("test_download_from_client_success: PASSED - File downloaded and content matches.")

    @patch('server.requests.get')
    def test_download_from_client_error(self, mock_get):
        mock_response = MagicMock()
        mock_response.__enter__.return_value = mock_response
        mock_response.raise_for_status.side_effect = Exception('Download failed!')
        mock_get.return_value = mock_response
        with self.assertLogs('server', level='ERROR') as cm:
            server.download_from_client('127.0.0.1', 5001, '/tmp/should_not_exist.txt')
        self.assertTrue(any('Download failed' in msg for msg in cm.output[0:]))
        logger.info("test_download_from_client_error: PASSED - Error handled and logged correctly.")

if __name__ == '__main__':
    unittest.main()
