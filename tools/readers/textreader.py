from tools.readers.base import BaseFileReader
from pathlib import Path

class TextReader(BaseFileReader):
    """
    Reader for plain text and markdown files.
    Supports: .txt, .md
    """

    def read(self, path: str) -> dict:
        path_obj = Path(path)

        try:
            with open(path_obj, "r", encoding="utf-8", errors="ignore") as f:
                text = f.read()
        except Exception as e:
            raise RuntimeError(f"Failed to read text file: {path}") from e

        return {
            "type": "text",
            "text": text,
            "tables": [],
            "images": [],
            "metadata": {
                "filename": path_obj.name,
                "extension": path_obj.suffix,
                "num_characters": len(text)
            }
        }
