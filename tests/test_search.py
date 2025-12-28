from local_search_engine.index_store import IndexStore
from local_search_engine.search_service import SearchService

def test_search_results():
    store = IndexStore()
    store.add("python", "file1.txt")
    store.add("python", "file2.txt")
    store.add("engine", "file1.txt")

    search = SearchService(store)
    results = search.search("python engine")

    assert results["file1.txt"] == 2
    assert results["file2.txt"] == 1
    