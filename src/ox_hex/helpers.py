from pathlib import Path


def get_file_size(filename):
    path = Path(filename)

    if not path.is_file():
        raise FileNotFoundError(f"File not found: {filename}")

    return path.stat().st_size


def format_size(size):
    units = ["B", "KB", "MB", "GB", "TB"]

    for unit in units:
        if size < 1024 or unit == "TB":
            return f"{size:.2f} {unit}"

        size /= 1024

    return f"{size:.2f} PB"
