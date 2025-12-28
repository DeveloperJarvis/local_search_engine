from local_search_engine.index_store import IndexStore
from local_search_engine.indexer import Indexer
import tempfile
import os

def text_index_file():
    store = IndexStore()
    indexer = Indexer(store)

    with tempfile.NamedTemporaryFile(delete=False, mode="w") as f:
        f.write("Python search engine")
        path = f.name

    indexer.index_file(path)

    assert "python" in store.index
    os.remove(path)
