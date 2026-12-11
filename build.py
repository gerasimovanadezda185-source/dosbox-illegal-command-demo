import struct
from pathlib import Path


OUTPUT = Path(__file__).with_name("ILLEGAL.EXE")

# mov ax, cs
# mov ds, ax
# mov dx, message
# mov ah, 09h
# int 21h
# mov ax, 4c00h
# int 21h
CODE = bytes.fromhex(
    "8cc8"
    "8ed8"
    "ba1000"
    "b409"
    "cd21"
    "b8004c"
    "cd21"
)
MESSAGE = b"Illegal command: GAMEX.EXE.\r\n$"


def build():
    image = CODE + MESSAGE
    file_size = 32 + len(image)
    cblp = file_size % 512
    pages = (file_size + 511) // 512

    header = struct.pack(
        "<14H",
        0x5A4D,
        cblp,
        pages,
        0,       # relocation items
        2,       # header size: 32 bytes
        0,       # minimum extra paragraphs
        0xffff,  # maximum extra paragraphs
        0,       # initial SS
        0,       # initial SP
        0,       # checksum
        0,       # initial IP
        0,       # initial CS
        0,       # relocation table offset
        0,       # overlay number
    )
    header += b"\0" * 4

    OUTPUT.write_bytes(header + image)
    return OUTPUT


if __name__ == "__main__":
    print(build())
