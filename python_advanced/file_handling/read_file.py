#!/usr/bin/env python3


def read_file(filename=""):
    """Opens a file and prints its contents"""
    with open(filename) as file:
        print (file.read())
