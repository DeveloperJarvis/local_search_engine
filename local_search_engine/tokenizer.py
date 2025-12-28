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
# tokenizer MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import re
from typing import List
from string import punctuation


class TokenizerError(Exception):
    """Custom exception for tokenizer"""
    pass

# --------------------------------------------------
# tokenizer
# --------------------------------------------------
class Tokenizer:
    """
    Responsibility:
    - Convert raw text into searchable tokens
    """

    def normalize_text(raw_text: str):
        pass

    def split_text_into_words(raw_text: str):
        pass

    def remove_punctuation(raw_text: str):
        pass

    def remove_stop_words(raw_text: str):
        pass
    
    @staticmethod
    def tokenize(text: str) -> List[str]:
        if not text:
            return []
        tokens = re.findall(f"[a-zA-Z0-9]+", text.lower())
        return tokens