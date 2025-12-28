from local_search_engine.tokenizer import Tokenizer

def test_tokenize_help():
    text = "Hello World!"
    assert Tokenizer.tokenize(text) == ["hello", "world"]

def test_tokenize_empty():
    assert Tokenizer.tokenize("") == []