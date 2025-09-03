#!/bin/env python3

import sys

def main(in_folder: str, out_file: str) -> int:
    print(f"Reading from {in_folder} to create {out_file}.")
    return 0

if __name__ == "__main__":
    out_file = "/etc/firefox/polcises/policies.json"
    in_folder = out_file + ".d"

    if (len(sys.argv) < 1 or len(sys.argv) > 3):
        print ("Incorrect number of arguments")
        sys.exit(0)

    if (len(sys.argv) > 1):
        in_folder = sys.argv[1]

    if (len(sys.argv) == 3):
        out_file = sys.argv[2]

    sys.exit(main(in_folder, out_file))
