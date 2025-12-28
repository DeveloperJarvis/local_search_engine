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
# local_search_engine MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import argparse
from file_scanner import FileSystemScanner
# from index_store import IndexStore
# from sqlite_index_store import SQLiteIndexStore
from store_factory import create_store
from indexer import Indexer
from search_service import SearchService


def main():
    parser = argparse.ArgumentParser(
        description="Local Search Engine"
    )

    parser.add_argument(
        "--store",
        choices=["memory", "json", "sqlite"],
        default="sqlite",
        help="Index store backend"
    )

    parser.add_argument(
        "--reindex",
        action="store_true",
        help="Clear existing index before indexing"
    )

    parser.add_argument(
        "--stats",
        action="store_true",
        help="Show index statistics"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    index_parser = subparsers.add_parser("index")
    index_parser.add_argument("directory")

    search_parser = subparsers.add_parser("search")
    search_parser.add_argument("query")

    args = parser.parse_args()

    # store = IndexStore()
    store = create_store(args.store)
    indexer = Indexer(store)
    search_service = SearchService(store)

    if args.command == "index":

        if args.reindex:
            print("Reindexing: clearing exisitng index...")
            store.clear()

        files = FileSystemScanner.scan(args.directory)
        for file in files:
            indexer.index_file(file)
        
        if args.store == "json":
            store.save()

        print(f"Indexed {len(files)} files")
    
    elif args.command == "search":
        results = search_service.search(args.query)
        if not results:
            print("No matches found")
        else:
            for file, score in results.items():
                print(f"{file} (score={score})")
    
    if args.stats:
        stats = store.stats()
        print(f"Files indexed: {stats['files']}")
        print(f"Unique tokens: {stats['tokens']}")
        print(f"Total size: {stats['size']} bytes")
        return

if __name__ == "__main__":
    main()
