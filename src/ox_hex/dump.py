def format_dump(chunks, width=16):
    offset = 0

    for chunk in chunks:
        hex_part = " ".join(
            f"{byte:02X}" for byte in chunk
        )

        ascii_part = "".join(
            chr(byte) if 32 <= byte <= 126 else "."
            for byte in chunk
        )

        yield (
            f"{offset:08X}  "
            f"{hex_part:<{width * 3 - 1}}  "
            f"{ascii_part}"
        )

        # Next line starts where this chunk ends!
        offset += len(chunk)
