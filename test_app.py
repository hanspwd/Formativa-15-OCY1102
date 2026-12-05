import unittest
from app import app

class TestApp(unittest.TestCase):
    def test_hello(self):
        r = app.test_client().get('/hello?name=TEST')
        self.assertEqual(r.status_code, 200)
        self.assertIn(b'Hello, TEST!', r.data)

    def test_xss_escapado(self):
        r = app.test_client().get('/hello?name=<script>alert(1)</script>')
        self.assertNotIn(b'<script>', r.data)

if __name__ == '__main__':
    unittest.main()
