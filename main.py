"""Entrypoint for the make.fun cat night-shift image bounty.

The deliverable is image.png (1024x1024) in this directory.
"""
import os

if __name__ == "__main__":
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "image.png")
    print(path, os.path.getsize(path), "bytes")
