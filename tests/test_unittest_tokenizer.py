import unittest
from local_search_engine.tokenizer import Tokenizer

class TestTokenizer(unittest.TestCase):

    def test_tokenize(self):
        text = "Hello, world! This is a test."
        expected_tokens = ["hello", "world", 
                           "this", "is", "a", "test"]
        self.assertEqual(Tokenizer.tokenize(text), expected_tokens)
    
    def test_empty_string(self):
        self.assertEqual(Tokenizer.tokenize(""), [])
    
    def test_special_characters(self):
        text = "Test@123, should-keep!"
        expected_tokens = ["test", "123", "should", "keep"]
        self.assertEqual(
            Tokenizer.tokenize(text), expected_tokens
        )


if __name__ == "__main__":
    unittest.main()