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
# indexer MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
from tokenizer import Tokenizer
from index_store import IndexStore
from file_scanner import FileReader

# --------------------------------------------------
# indexer
# --------------------------------------------------
class Indexer:
    """
    Responsibility:
    - Build and update search index
    
    Index Type:
    - Inverted index
    """
    
    def __init__(self, store: IndexStore) -> None:
        self.store = store
    
    def index_file(self, file_path: str) -> None:
        if hasattr(self.store, "needs_reindex"):
            if not self.store.needs_reindex(file_path):
                return
            self.store.remove_file(file_path)
        try:
            text = FileReader.read_file(file_path)
        except Exception:
            return
        
        tokens = Tokenizer.tokenize(text)
        for token in tokens:
            self.store.add(token, file_path)
        
        if hasattr(self.store, "update_file_meta"):
            self.store.update_file_meta(file_path)
