import io
import unittest

import cv2
import numpy as np

from app import app


class ImageRecognitionAppTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()
        self.client.testing = True

    def test_home_page(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Image Recognition System', response.data)

    def test_predict_endpoint(self):
        image = np.zeros((224, 224, 3), dtype=np.uint8)
        image[:, :, 0] = 255
        _, encoded = cv2.imencode('.jpg', image)
        response = self.client.post(
            '/predict',
            data={'image': (io.BytesIO(encoded.tobytes()), 'sample.jpg')},
            content_type='multipart/form-data',
        )
        self.assertEqual(response.status_code, 200)
        payload = response.get_json()
        self.assertIn('prediction', payload)
        self.assertIn('confidence', payload)


if __name__ == '__main__':
    unittest.main()
