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
import re

class Query:
    def __init__(self, tokens, mode):
        self.tokens = tokens
        self.mode = mode # AND, OR , PHASE
    
def parse_query(query: str) -> Query:
        query = query.strip()

        if query.startswith('"') and query.endswith('"'):
            phrase = query[1:-1].lower()
            return Query(phrase.split(), "PHRASE")
        
        if " OR " in query:
            tokens = [t.lower() 
                      for t in query.split(" OR ")
                ]
            return Query(tokens, "OR")
        
        tokens = re.findall(r"[a-zA-Z0-9]+", query.lower())
        return Query(tokens, "AND")
