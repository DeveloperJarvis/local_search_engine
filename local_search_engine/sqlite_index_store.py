# --------------------------------------------------
# -*- Python -*- Compatibility Header
#
# Copyright (C) 2023 Developer Jarvis (Pen Name)
#
# This file is part of the local_search_engine Library. This library is free
# software; you can redistribute it and/or modify it under the
# terms of the GNU General Public License as published by the
# Free Software Foundation; either version 3, or (at your option)
# any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program. If not, see <https://www.gnu.org/licenses/>.
#
# SPDX-License-Identifier: GPL-3.0-or-later
#
# local_search_engine - Index local files and perform keyword search
#                       Skills: indexing, tokenization, file traversal
#
# Author: Developer Jarvis (Pen Name)
# Contact: https://github.com/DeveloperJarvis
#
# --------------------------------------------------

# --------------------------------------------------
# sqllite_index_store MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import sqlite3
import os
from typing import Set


# --------------------------------------------------
# SQLite Index Store
# --------------------------------------------------
class SQLiteIndexStore:
    def __init__(self, db_path: str = "index.db"):
        self.db_path = db_path
        self._init_db()
    
    def _init_db(self):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS inverted_index (
                         token TEXT NOT NULL,
                         file_path TEXT NOT NULL,
                         PRIMARY KEY (token, file_path)
                    )
            """)
            conn.execute("""
                CREATE TABLE IF NOT EXISTS file_meta (
                         file_path TEST PRIMARY KEY,
                         mtime REAL,
                         size INTEGER
                    )
            """)
            conn.execute("""
                CREATE INDEX IF NOT EXISTS ids_token
                ON inverted_index(token)
            """)
    
    # ---------- indexing ----------
    def add(self, token: str, file_path: str) -> None:
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                INSERT OR IGNORE INTO inverted_index 
                    (token, file_path) VALUES (?, ?)
            """,
            (token, file_path)
            )
    
    def update_file_meta(self, file_path: str):
        stat = os.stat(file_path)
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                INSERT OR REPLACE INTO file_meta
                (file_path, mtime, size)
                VALUES (?, ?, ?)
            """, (file_path, stat.st_mtime, stat.st_size))
    
    def needs_reindex(self, file_path: str) -> bool:
        if not os.path.exists(file_path):
            return False
        
        stat = os.stat(file_path)
        with sqlite3.connect(self.db_path) as conn:
            row = conn.execute(
                """SELECT mtime FROM file_meta 
                    WHERE file_path = ?
                """,
                (file_path,)
            ).fetchone()
        
        return row is None or stat.st_mtime > row[0]

    def remove_file(self, file_path: str):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                """DELETE FROM inverted_index 
                    WHERE file_path = ?
                """,
                (file_path,)
            )
            conn.execute(
                """DELETE FROM file_meta
                WHERE file_path = ?
                """,
                (file_path,)
            )
    
    # ---------- querying ----------
    def get(self, token: str) -> Set[str]:
        with sqlite3.connect(self.db_path) as conn:
            rows = conn.execute(
                """SELECT file_path FROM inverted_index
                    WHERE token = ?""",
                    (token,)
            ).fetchall()
            return {row[0] for row in rows}
    
    def status(self):
        with sqlite3.connect(self.db_path) as conn:
            files = conn.execute(
                "SELECT COUNT(*) FROM file_meta"
            ).fetchone()[0]

            tokens = conn.execute(
                """SELECT COUNT(DISTINCT token) 
                    FROM inverted_index
                """
            ).fetchone()[0]

            size = conn.execute(
                "SELECT SUM(size) FROM file_meta"
            ).fetchone()[0] or 0
        
        return {
            "files": files,
            "tokens": tokens,
            "size": size
        }

    
    def clear(self) -> None:
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("DELETE FROM inverted_index")
            conn.execute("DELETE FROM file_meta")
