#!/usr/bin/env python3
"""writes to a text file and returns the number of characters written"""


def write_file(filename="", text=""):
    """Opens a file and writes given text into it"""
    with open(filename, "w", encoding="utf-8") as file:
        return file.write(text)
