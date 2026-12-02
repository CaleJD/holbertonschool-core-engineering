#!/usr/bin/env python3
"""Appends to a text file and returns the number of characters written"""


def append_write(filename="", text=""):
    """Opens a file and appends a given text into it"""
    with open(filename, "a", encoding="utf-8") as file:
        return file.write(text)
