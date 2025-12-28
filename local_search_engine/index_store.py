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
# index_store MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
from collections import defaultdict
from typing import Dict, Set


# --------------------------------------------------
# index store
# --------------------------------------------------
class IndexStore:
    """
    Responsibility:
    - Store index in memory or disk

    Options:
    - In-memory dictionary (small datasets)
    - Serialized index (JSON / pickle)
    - Lightweight database (SQLite)
    """

    def __init__(self):
        self.index: Dict[str, Set[str]] = defaultdict(set)

    def add(self, token: str, file_path: str) -> None:
        self.index[token].add(file_path)
    
    def get(self, token: str) -> Set[str]:
        return self.index.get(token, set())
    
    def clear(self) -> None:
        self.index.clear()
