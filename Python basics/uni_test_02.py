import unittest
import uni_test_01

class TestCapText(unittest.TestCase):
    def test_cap_text(self):
        text = "hello world"
        result = uni_test_01.cap_text(text)
        self.assertEqual(result, "Hello World")

    def test_cap_text_empty_string(self):
        text = ""
        result = uni_test_01.cap_text(text)
        self.assertEqual(result, "")

if __name__ == '__main__':
    unittest.main()