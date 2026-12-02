#!/usr/bin/env python3


"""Opens a file and prints its contents"""
def read_file(filename=""):
    with open(filename) as file:
        print (file.read())
