import pathlib
body = pathlib.Path("manuscript/BOOK.md").read_text(encoding="utf-8").replace("\r\n", "\n")
pathlib.Path("_book.md").write_text(body, encoding="utf-8")
print("ok")
