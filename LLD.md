# 📁 Local Search Engine – Low Level Design (LLD)

## 1. Problem Statement

Design a local search engine that:

- Traverses directories on a local file system
- Indexes file contents
- Supports keyword-based search
- Returns matching files with relevance ranking

---

## 2. Functional Requirements

### Core Features

1. Recursively scan directories
2. Read supported file types (e.g., `.txt`, `.md`, `.log`)
3. Tokenize file contents
4. Build and maintain an index
5. Perform keyword search
6. Rank results by relevance

### Optional Features

- Case-insensitive search
- Stop-word filtering
- Phrase search
- Incremental re-indexing
- Result highlighting

---

## 3. Non-Functional Requirements

- Efficient indexing for large directories
- Low memory overhead
- Fast search response
- Extensible to new file formats
- Fault tolerance for unreadable files

---

## 4. High-Level Architecture

```
User
 ↓
Search Interface
 ↓
Query Processor
 ↓
Inverted Index
 ↑
Indexer
 ↑
File System Scanner
```

---

## 5. Core Components & Responsibilities

### 5.1 File System Scanner

**Responsibility**

- Traverse directories recursively
- Identify indexable files

**Key Tasks**

- Directory traversal
- File filtering by extension
- Permission checks

**Inputs**

- Root directory path
- Allowed file extensions

**Outputs**

- List of file paths

---

### 5.2 File Reader

**Responsibility**

- Read file contents safely

**Key Tasks**

- Handle encoding issues
- Skip binary or corrupted files

**Inputs**

- File path

**Outputs**

- Raw text content

---

### 5.3 Tokenizer

**Responsibility**

- Convert raw text into searchable tokens

**Key Tasks**

- Normalize text (lowercase)
- Split text into words
- Remove punctuation
- Remove stop words (optional)

**Inputs**

- Raw text

**Outputs**

- List of tokens

---

### 5.4 Indexer

**Responsibility**

- Build and update search index

**Index Type**

- **Inverted Index**

**Structure**

```
word → {
    file_path → frequency,
    file_path → frequency
}
```

**Key Tasks**

- Add tokens to index
- Maintain word frequency per file
- Support incremental updates

---

### 5.5 Index Storage

**Responsibility**

- Store index in memory or disk

**Options**

- In-memory dictionary (small datasets)
- Serialized index (JSON / pickle)
- Lightweight database (SQLite)

---

### 5.6 Query Processor

**Responsibility**

- Parse and execute search queries

**Key Tasks**

- Tokenize search query
- Lookup tokens in index
- Combine results

**Search Types**

- Single keyword search
- Multi-keyword AND search
- OR search (optional)

---

### 5.7 Ranking Engine

**Responsibility**

- Rank search results

**Scoring Methods**

- Term frequency (TF)
- File occurrence count
- Simple relevance score

**Output**

- Sorted list of files by relevance

---

### 5.8 Result Formatter

**Responsibility**

- Prepare search output

**Includes**

- File path
- Match count
- Preview snippet (optional)

---

## 6. Data Structures

### Inverted Index

```
{
  "search": {
      "/docs/file1.txt": 3,
      "/docs/file2.txt": 1
  },
  "engine": {
      "/docs/file1.txt": 2
  }
}
```

### File Metadata (Optional)

```
{
  "/docs/file1.txt": {
      "size": 10KB,
      "last_modified": timestamp
  }
}
```

---

## 7. Search Flow

1. User enters keyword(s)
2. Query Processor tokenizes input
3. Tokens searched in inverted index
4. Matching files retrieved
5. Results ranked
6. Output returned to user

---

## 8. Indexing Flow

1. Scanner finds files
2. File Reader reads contents
3. Tokenizer processes text
4. Indexer updates inverted index
5. Index stored in memory/disk

---

## 9. Error Handling

- Skip unreadable files
- Log permission errors
- Ignore unsupported formats
- Gracefully handle empty queries

---

## 10. Performance Considerations

- Avoid loading large files fully
- Use streaming reads
- Batch indexing
- Limit index size using pruning
- Cache frequently searched terms

---

## 11. Scalability

| Aspect            | Approach             |
| ----------------- | -------------------- |
| Large directories | Incremental indexing |
| Memory            | Disk-backed index    |
| Speed             | In-memory caching    |
| Extensibility     | Pluggable tokenizers |

---

## 12. Security Considerations

- Restrict directory access
- Avoid indexing sensitive paths
- Handle symbolic links carefully

---

## 13. Testing Strategy

### Unit Tests

- Tokenizer correctness
- Index updates
- Query parsing

### Integration Tests

- End-to-end indexing + search
- Permission edge cases

---

## 14. Interview Talking Points

> “I used an inverted index for fast keyword lookup, tokenized content during indexing, and applied term frequency-based ranking to retrieve relevant local files efficiently.”

---

## 15. Possible Extensions

- Phrase search
- Regex search
- File-type-specific parsers
- GUI / CLI interface
- Multithreaded indexing

---

## ✅ Summary

This design:

- Uses **classic information retrieval concepts**
- Is **efficient and scalable**
- Is **easy to implement in Python**
- Is **excellent for interviews & portfolios**
