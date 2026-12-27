# OX-Hex

\<p align="center">   \<img src="assets/ox-hex-banner.svg" width="100%" alt="OX-Hex"> \</p>

\<p align="center">   A small binary file inspector for the command line.   \<br>   Reads raw bytes and displays them in hexadecimal and ASCII. \</p>

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Python-3.12%2B-3776AB?style=flat-square&logo=python&logoColor=white](https://img.shields.io/badge/Python-3.12%2B-3776AB?style=flat-square\&logo=python\&logoColor=white)">
&#x20; \<img src="[https://img.shields.io/badge/License-MIT-8A8A8A?style=flat-square](https://img.shields.io/badge/License-MIT-8A8A8A?style=flat-square)">
&#x20; \<img src="[https://img.shields.io/badge/Version-0.1.0-168AAD?style=flat-square](https://img.shields.io/badge/Version-0.1.0-168AAD?style=flat-square)">
\</p>

---

## About

OX-Hex is a Python command-line tool for looking at the raw contents of a file.

Most of the time, we open files through applications that interpret their contents for us. OX-Hex takes a different approach: it reads the actual bytes and displays them as hexadecimal values alongside their ASCII representation.

It works with different file types, including Python scripts, text files, images, archives, and other binary files.

The idea behind this project is to make it easier to explore how files are stored at the byte level.

## What it does

- **Hex output:** Displays each byte as a hexadecimal value.
- **ASCII view:** Shows readable characters beside the hexadecimal data.
- **Chunk reading:** Reads a file in smaller pieces instead of loading the entire file into memory.
- **File information:** Displays the inspected file's size.
- **Command-line interface:** Works directly from the terminal.

## Example

For a file containing:

```text
hey im omnex
how are you
its working!
hey binary!!!!
```

OX-Hex displays something like this:

```text
File: sample.txt
Size: 55.00 B

00000000  68 65 79 20 69 6D 20 6F 6D 6E 65 78 0D 0A 68 6F  hey im omnex..ho
00000010  77 20 61 72 65 20 79 6F 75 0D 0A 69 74 73 20 77  w are you..its w
00000020  6F 72 6B 69 6E 67 21 0D 0A 68 65 79 20 62 69 6E  orking!..hey bin
00000030  61 72 79 21 21 21 21 0D 0A                       ary!!!!..
```

The output is divided into three parts:

| Section        | Description                           |
| -------------- | ------------------------------------- |
| `00000000`     | Position of the first byte in the row |
| `68 65 79...`  | Hexadecimal representation            |
| `hey im omnex` | Readable ASCII characters             |

The `0D 0A` values represent a Windows-style line ending (`CRLF`). Since they aren't printable characters, OX-Hex displays them as dots in the ASCII column.

## How it works

OX-Hex is built around a straightforward process.

**Reading the file**

The file is opened using Python's binary mode:

```python
with path.open("rb") as file:
```

The `rb` mode reads bytes directly instead of decoding the contents as text.

**Reading in chunks**

Rather than loading the entire file at once, OX-Hex reads a small portion at a time.

```python
chunk = file.read(16)
```

Each read returns up to 16 bytes. The next read continues from where the previous one stopped.

**Converting bytes to hexadecimal**

Python's hexadecimal formatting makes it easy to represent each byte:

```python
f"{byte:02X}"
```

For example, the character `A` has the hexadecimal value `41`.

**Creating the ASCII representation**

Printable ASCII characters are displayed normally. Other byte values are replaced with a dot.

```python
chr(byte) if 32 <= byte <= 126 else "."
```

**Tracking the offset**

Every row starts with the position of its first byte. The offset increases by the number of bytes processed in the previous chunk.

This makes it possible to follow the file from beginning to end.

## Installation

You'll need:

- Python 3.12 or newer
- Git
- pip

Clone the repository and install OX-Hex in editable mode.

### Windows

**PowerShell**

```powershell
git clone https://github.com/oxcodexx/OX-Hex.git
cd OX-Hex

py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1

python -m pip install -e .
```

### Linux

**Terminal**

```bash
git clone https://github.com/oxcodexx/OX-Hex.git
cd OX-Hex

python3.12 -m venv .venv
source .venv/bin/activate

python -m pip install -e .
```

### macOS

**Terminal**

```bash
git clone https://github.com/oxcodexx/OX-Hex.git
cd OX-Hex

python3.12 -m venv .venv
source .venv/bin/activate

python -m pip install -e .
```

### Termux

**Android**

```bash
pkg update
pkg install git python

git clone https://github.com/oxcodexx/OX-Hex.git
cd OX-Hex

python -m venv .venv
source .venv/bin/activate

python -m pip install -e .
```

## Usage

Once installed, the `ox-hex` command will be available in your terminal.

Inspect a file:

```bash
ox-hex sample.txt
```

Inspect a Python file:

```bash
ox-hex main.py
```

Other examples:

```bash
ox-hex image.png
ox-hex archive.zip
ox-hex document.pdf
```

To see the available arguments:

```bash
ox-hex --help
```

## Project structure

```text
OX-Hex/
│
├── assets/
│   └── ox-hex-banner.svg
│
├── src/
│   └── ox_hex/
│       ├── __init__.py
│       ├── main.py
│       ├── file.py
│       ├── dump.py
│       └── helpers.py
│
├── pyproject.toml
├── README.md
├── LICENSE
└── .gitignore
```

| File             | Purpose                                           |
| ---------------- | ------------------------------------------------- |
| `main.py`        | Handles command-line arguments and output         |
| `file.py`        | Opens and reads files in binary mode              |
| `dump.py`        | Converts chunks into hexadecimal and ASCII output |
| `helpers.py`     | Handles file size information and formatting      |
| `pyproject.toml` | Contains package and installation configuration   |

## Open source

OX-Hex is an open-source project released under the MIT License.

You are free to read the source code, learn from it, modify it, and build your own version under the terms of the license.

Want to make an improvement?

1. Fork this repository on GitHub.
2. Clone your fork to your computer.
3. Make your changes.
4. Test your changes.
5. Submit a Pull Request with a short explanation of what you changed.

Bug reports and suggestions are welcome too. You can open an Issue on the repository.

## Development

This is an ongoing project. The current version focuses on basic binary inspection and a simple terminal workflow.

Some ideas for future development include:

- Custom bytes-per-row settings.
- Inspecting files from a specific offset.
- Limiting how many bytes are displayed.
- Searching for hexadecimal byte sequences.

These features are planned, not part of the current release.

## License

OX-Hex is distributed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

\<p align="center">   \<b>OX-Hex\</b>   \<br>   Developed by OX-CODEX   \<br>\<br>   \<a href="[https://github.com/oxcodexx](https://github.com/oxcodexx)">GitHub\</a> \</p>
