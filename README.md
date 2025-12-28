# 🔍 Local Search Engine

A lightweight **local file search engine** built in Python that **indexes files on your system and performs fast keyword searches** using classic information-retrieval techniques.

---

## 📌 Overview

**local_search_engine** scans directories, tokenizes file contents, builds an inverted index, and allows users to search for keywords across local files efficiently.

This project is designed for:

- Learning **indexing & tokenization**
- Practicing **file traversal**
- Understanding **search engine fundamentals**
- Interview-ready **LLD / system design demos**

---

## ✨ Features

- Recursive directory traversal
- Keyword-based search
- Inverted index for fast lookups
- Case-insensitive tokenization
- File-level relevance scoring
- Graceful handling of unreadable files

---

## 🧠 Core Concepts Used

| Concept        | Description                            |
| -------------- | -------------------------------------- |
| File Traversal | Recursive scanning of directories      |
| Tokenization   | Breaking text into searchable tokens   |
| Indexing       | Inverted index for word → file mapping |
| Searching      | Keyword matching with relevance        |
| Ranking        | Frequency-based result sorting         |

---

## 🗂 Project Structure

```
local_search_engine/
│
├── main.py                 # CLI entry point
├── indexer.py              # Builds inverted index
├── search_service.py       # Handles queries
├── tokenizer.py            # Tokenization logic
├── file_scanner.py         # Directory traversal
├── index_store.py          # Index storage abstraction
│
├── README.md
└── LICENSE
```

---

## ⚙ How It Works

### Indexing Flow

1. Scan directories recursively
2. Read file contents
3. Tokenize text
4. Build inverted index
5. Store index in memory / disk

### Search Flow

1. Accept keyword input
2. Tokenize query
3. Lookup tokens in index
4. Rank matching files
5. Return sorted results

---

## 📄 Supported File Types

- `.txt`
- `.md`
- `.log`

_(Easily extensible to other formats)_

---

## 🚀 Usage (Conceptual)

```bash
# Index a directory
python main.py index ./documents

# Search for a keyword
python main.py search "python"
```

_(Exact CLI options depend on implementation)_

```bash
python main.py index ./documents --store sqlite
python main.py search "module" --store sqlite

python main.py index ./documents --store json
python main.py search "sorted" --store json

# reindexing
python main.py index ./documents --reindex
python main.py index ./documents --store sqlite --reindex

```

---

## 🧪 Error Handling

- Skips unreadable or restricted files
- Ignores unsupported formats
- Handles empty or invalid queries safely

---

## 📈 Performance Considerations

- Uses inverted index for O(1) keyword lookup
- Tokenization done once during indexing
- Optional disk-based index for large datasets

---

## 🔐 Security Considerations

- No network access
- Works only on user-provided directories
- Avoids indexing restricted paths

---

## 🧩 Extensibility Ideas

- Phrase search
- Boolean queries (AND / OR)
- File preview snippets
- Multithreaded indexing
- GUI or web interface
- Persistent index using SQLite

---

## 🧪 Testing Strategy

- Unit tests for tokenizer and indexer
- Integration tests for search accuracy
- Edge case tests (empty files, permissions)

---

## 🧑💻 Skills Demonstrated

- Python file handling
- Data structures (dict, set)
- Text processing
- Search engine fundamentals
- Clean architecture & modular design

---

## 📜 License

This project is licensed under the **GNU General Public License v3.0 or later**.

See the [LICENSE](https://www.gnu.org/licenses/gpl-3.0.html) file for details.

---

## 👤 Author

**Developer Jarvis** (Pen Name)
GitHub: [https://github.com/DeveloperJarvis](https://github.com/DeveloperJarvis)

---

## ⭐ Why This Project?

> “This project demonstrates how real search engines work at a fundamental level using clean, readable Python code.”

Perfect for:

- Interviews
- Portfolios
- Learning indexing systems
