#!/usr/bin/env python3
"""Opens a file and prints its contents"""


def read_file(filename=""):
    """Print the contents of text file to stdout"""
    with open(filename, "r", encoding="utf-8") as file:
        print (file.read(), end='')
