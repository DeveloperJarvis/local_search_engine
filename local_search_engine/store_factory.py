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
# store_factory MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
from index_store import IndexStore
from json_index_store import JSONIndexStore
from sqlite_index_store import SQLiteIndexStore


def create_store(store_type: str):
    store_type = store_type.lower()

    if store_type == "memory":
        return IndexStore()
    
    if store_type == "json":
        return JSONIndexStore("index.json")
    
    if store_type == "sqlite":
        return SQLiteIndexStore("index.db")

    raise ValueError(f"Unknown store type: {store_type}")
