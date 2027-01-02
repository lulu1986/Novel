"""复制为独立的作品入口并填写本书配置。"""
from pathlib import Path
from os import getenv
from publish_core import Book

BOOK = Book(
    account="example-account",
    title="作品名",
    book_id=getenv("FANQIE_BOOK_ID", ""),
    manuscript=Path("/path/to/manuscript.txt"),
    receipts=Path("/path/to/receipts/example-account"),
    times=("07:00", "11:00"),
)
