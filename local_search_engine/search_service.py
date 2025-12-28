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
# search_service MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
from typing import List, Dict
from index_store import IndexStore
from tokenizer import Tokenizer
from file_scanner import FileReader

from query_parser import parse_query
from collections import Counter


class SearchService:
    """
    Handles keyword search
    """

    def __init__(self, store: IndexStore):
        self.store = store
    
    def search(self, query: str) -> Dict[str, int]:
        # tokens = Tokenizer.tokenize(query)
        # scores: Dict[str, int] = {}

        # for token in tokens:
        #     for file_path in self.store.get(token):
        #         scores[file_path] = scores.get(file_path, 0) + 1
        
        # return dict(sorted(
        #     scores.items(),
        #     key=lambda x: x[1],
        #     reverse=True
        # ))
        q = parse_query(query)

        if q.mode == "OR":
            result = set()
            for token in q.tokens:
                result |= self.store.get(token)
            return {f: 1 for f in result}
        
        if q.mode == "AND":
            sets = [self.store.get(t) for t in q.tokens]
            if not sets:
                return {}
            result = set.intersection(*sets)
            return {f: len(q.tokens) for f in result}

        # PHRASE search (slow but correct)
        results = {}
        for token in q.tokens:
            for file_path in self.store.get(token):
                try:
                    text = FileReader.read_file(
                        file_path
                    ).lower()
                    if " ".join(q.tokens) in text:
                        results[file_path] = len(q.tokens)
                except Exception:
                    pass
        return results
