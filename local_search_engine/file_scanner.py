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
# file_scanner MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import os
from typing import List


class FileSystemScanningError(Exception):
    """Custom error for File System Scanner"""
    pass

# --------------------------------------------------
# file system scanner
# --------------------------------------------------
class FileSystemScanner:
    """
    Responsibility:
    - Traverse directory recursively
    - Identify indexable files
    """
    SUPPORTED_EXTENSIONS = (".txt", ".md", ".log")

    @staticmethod
    def scan(directoy: str) -> List[str]:
        files = []
        for root, _, filenames in os.walk(directoy):
            for name in filenames:
                if name.lower().endswith(
                    FileSystemScanner.SUPPORTED_EXTENSIONS
                ):
                    files.append(os.path.join(root, name))
        return files


# --------------------------------------------------
# file reader
# --------------------------------------------------
class FileReader:
    """
    Scans 
    Responsibility:
    - Read file contents safely
    """
    @staticmethod
    def read_file(file_path: str) -> str:
        if not file_path:
            raise FileSystemScanningError(
                "File path cannot be empty"
            )
        
        if not os.path.exists(file_path):
            raise FileSystemScanningError(
                "File not available at provided path"
            )
        
        with open(
            file_path, "r", encoding="utf-8", errors="ignore"
        ) as f:
            content = f.read()
        
        return content
