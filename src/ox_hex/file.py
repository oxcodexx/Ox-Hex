from pathlib import Path


def read_file(filename, chunk_size=16):
    path = Path(filename)

    if not path.is_file():
        raise FileNotFoundError(f"File not found: {filename}")

    with path.open("rb") as file:
        while True:
            chunk = file.read(chunk_size)

            if not chunk:
                break

            yield chunk
            
