#!/usr/bin/env python3
"""One-sentence entry for make.fun b1692 charger-march bounty."""

import os

ENTRY = "You left your charger here in March and I still plug it in sometimes, like you might come back for it."
MAX_CHARS = 240

def main():
    assert len(ENTRY) <= MAX_CHARS, f"Entry exceeds {MAX_CHARS} characters: {len(ENTRY)}"
    out_path = os.environ.get("ENTRY_OUT")
    if out_path is None:
        out_path = "/output/entry.txt"
    
    # If ENTRY_OUT is a directory or has no .txt suffix, write entry.txt inside it
    if os.path.isdir(out_path) or not out_path.endswith(".txt"):
        out_path = os.path.join(out_path, "entry.txt")
    
    # Create parent directories
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
