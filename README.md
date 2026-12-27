
# OX-Hex

<p align="center">
  <img src="assets/ox-hex-banner.svg" width="100%" alt="OX-Hex">
</p>

<p align="center">
  A binary file inspector for the command line.<br>
  Reads raw bytes and displays hexadecimal values alongside ASCII.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12%2B-3776AB?style=flat-square&logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/License-MIT-8A8A8A?style=flat-square">
  <img src="https://img.shields.io/badge/Version-0.1.0-168AAD?style=flat-square">
</p>

<p align="center">
  <a href="https://github.com/oxcodexx/OX-Hex">
    <img src="https://img.shields.io/badge/VIEW%20SOURCE-0B1924?style=for-the-badge&logo=github&logoColor=67E8F9" alt="View Source">
  </a>
  <a href="https://github.com/oxcodexx/OX-Hex/issues/new">
    <img src="https://img.shields.io/badge/REPORT%20AN%20ISSUE-0B1924?style=for-the-badge&logo=github&logoColor=67E8F9" alt="Report an Issue">
  </a>
  <a href="https://github.com/oxcodexx/OX-Hex/fork">
    <img src="https://img.shields.io/badge/FORK%20PROJECT-0B1924?style=for-the-badge&logo=github&logoColor=67E8F9" alt="Fork Project">
  </a>
</p>

---

## About

OX-Hex is a Python command-line tool that shows what's inside a file at the byte level.

Instead of opening a file as normal text, it reads the original bytes and displays them in hexadecimal and ASCII format.

It can inspect different file types, including `.py`, `.txt`, `.jpg`, `.pdf`, and `.zip` files. The file extension doesn't determine how the contents are read.

## Features

- **Hexadecimal output** — Displays file bytes as hexadecimal values.
- **ASCII representation** — Shows printable characters beside their hex values.
- **Chunk-based reading** — Reads the file in small portions instead of loading everything into memory.
- **File size** — Displays the size of the inspected file.
- **Terminal interface** — Simple command-line usage.

## Example

Sample file:

```text
hey im omnex
how are you
its working!
hey binary!!!!
```

Output:

```text
File: sample.txt
Size: 57.00 B

00000000  68 65 79 20 69 6D 20 6F 6D 6E 65 78 0D 0A 68 6F  hey im omnex..ho
00000010  77 20 61 72 65 20 79 6F 75 0D 0A 69 74 73 20 77  w are you..its w
00000020  6F 72 6B 69 6E 67 21 0D 0A 68 65 79 20 62 69 6E  orking!..hey bin
00000030  61 72 79 21 21 21 21 0D 0A                       ary!!!!..
```

The output has three parts:

| Output | Meaning |
|---|---|
| `00000000` | Position of the first byte |
| `68 65 79...` | Hexadecimal values |
| `hey im omnex` | ASCII representation |

The `0D 0A` values represent a Windows-style line ending (`CRLF`). They appear as dots because they are not printable ASCII characters.

## How it works

**1. Reading the file**

OX-Hex opens files in binary mode:

```python
with path.open("rb") as file:
```

The `rb` mode reads the original bytes without decoding them as text.

**2. Reading chunks**

Instead of reading the entire file at once:

```python
chunk = file.read(16)
```

It reads up to 16 bytes at a time. The next read continues from the previous position.

**3. Hexadecimal conversion**

Each byte is formatted as a two-digit hexadecimal value:

```python
f"{byte:02X}"
```

For example, the letter `A` has the hexadecimal value `41`.

**4. ASCII conversion**

Printable ASCII bytes are converted into characters. Other bytes are displayed as dots:

```python
chr(byte) if 32 <= byte <= 126 else "."
```

**5. Offset calculation**

Each row displays the position of its first byte. After processing a chunk, the offset increases by the number of bytes in that chunk.

This keeps the displayed positions consistent throughout the file.

## Installation

**Requirements**

- Python 3.12 or newer
- Git
- pip

Clone the repository and install it in editable mode.

### Windows

PowerShell:

```powershell
git clone https://github.com/oxcodexx/OX-Hex.git
cd OX-Hex

py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1

python -m pip install -e .
```

### Linux

```bash
git clone https://github.com/oxcodexx/OX-Hex.git
cd OX-Hex

python3.12 -m venv .venv
source .venv/bin/activate

python -m pip install -e .
```

### macOS

```bash
git clone https://github.com/oxcodexx/OX-Hex.git
cd OX-Hex

python3.12 -m venv .venv
source .venv/bin/activate

python -m pip install -e .
```

### Termux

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

After installation, use the `ox-hex` command.

Inspect a text file:

```bash
ox-hex sample.txt
```

Inspect a Python file:

```bash
ox-hex main.py
```

Inspect other file types:

```bash
ox-hex image.png
ox-hex archive.zip
ox-hex document.pdf
```

Show help:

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

| File | Description |
|---|---|
| `main.py` | Handles arguments and terminal output |
| `file.py` | Reads files in binary mode |
| `dump.py` | Formats hexadecimal and ASCII output |
| `helpers.py` | Handles file size information |
| `pyproject.toml` | Package configuration |
| `assets/` | Project images and visual assets |

## Open source

OX-Hex is released under the MIT License.

The source code is public. Anyone can study it, fork it, modify it, or create their own version under the terms of the license.

If you want to contribute:

1. Fork the repository.
2. Clone your fork.
3. Make your changes.
4. Test them.
5. Open a Pull Request if you want to contribute those changes back.

You can also report bugs or suggest improvements through GitHub Issues.

## Future development

Some things I'd like to explore in later versions:

- Custom bytes per row.
- Reading from a specific offset.
- Limiting the number of bytes displayed.
- Searching for hexadecimal values.

These are ideas for future versions, not features available in 0.1.0.

## License

MIT License. See [LICENSE](LICENSE) for details.

---

<p align="center">
  <b>OX-Hex</b><br>
  Developed by OX-CODEX<br><br>
  <a href="https://github.com/oxcodexx">GitHub</a>
</p>
