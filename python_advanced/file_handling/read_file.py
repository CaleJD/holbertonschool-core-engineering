#!/usr/bin/env python3


def read_file(filename=""):
    """Opens a file and prints its contents"""
    with open(filename, "r", encoding="utf-8") as file:
        print (file.read(), end='')
