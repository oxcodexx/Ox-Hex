import argparse

from ox_hex.file import read_file
from ox_hex.dump import format_dump
from ox_hex.helpers import get_file_size, format_size


def main():
    parser = argparse.ArgumentParser(
        prog="ox-hex",
        description="A command-line binary file inspector."
    )

    parser.add_argument(
        "file",
        help="Path to the file you want to inspect."
    )

    args = parser.parse_args()

    try:
        size = get_file_size(args.file)

        print(f"\nFile: {args.file}")
        print(f"Size: {format_size(size)}")
        print()

        # Read and display one chunk at a time.
        chunks = read_file(args.file)

        for line in format_dump(chunks):
            print(line)

    except (FileNotFoundError, PermissionError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
