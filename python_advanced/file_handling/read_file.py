#!/usr/bin/env python3


"""Opens a file and prints its contents"""
def read_file(filename=""):
    with open(filename, "r", encoding="utf-8") as file:
        print (file.read(), end='')
