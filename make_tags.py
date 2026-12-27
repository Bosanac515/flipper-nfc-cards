"""Builds Flipper .nfc URL tags into ./nfc. Edit URLS, run: python make_tags.py"""
from pathlib import Path

URLS = {
    "bosatek": "https://bosatek.com",
    "portfolio": "https://portfolio.bosatek.com",
    "linkedin": "https://www.linkedin.com/in/aden-muhamedagic/",
}
# type: (total pages, size byte, version byte, factory bytes before the message)
CHIPS = {
    "213": (45, 0x12, 0x0F, bytes.fromhex("0103A00C34")),
    "215": (135, 0x3E, 0x11, b""),
}
# Longest prefix first; the number is the NDEF URI prefix code.
PREFIXES = (("https://www.", 2), ("https://", 4))


def hexs(data):
    return " ".join(f"{b:02X}" for b in data)


def build(name, url, chip):
    total, size, version, head = CHIPS[chip]
    prefix, code = next(p for p in PREFIXES if url.startswith(p[0]))
    payload = bytes([code]) + url[len(prefix):].encode("ascii")
    record = bytes([0xD1, 0x01, len(payload), ord("U")]) + payload
    user = head + bytes([0x03, len(record)]) + record + b"\xFE"
    user_pages = total - 9  # 4 header pages, 5 lock/config pages
    assert len(user) <= user_pages * 4, f"{url} is too long for NTAG{chip}"

    # Placeholder UID, only used when the Flipper emulates the tag. Writing keeps the card's own.
    uid = bytes([0x04, 0xB0, int(chip) & 0xFF, list(URLS).index(name), 0x5A, 0x11, 0x80])
    bcc0 = 0x88 ^ uid[0] ^ uid[1] ^ uid[2]
    bcc1 = uid[3] ^ uid[4] ^ uid[5] ^ uid[6]
    memory = (
        uid[:3] + bytes([bcc0]) + uid[3:] + bytes([bcc1, 0x48, 0, 0])
        + bytes([0xE1, 0x10, size, 0x00])
        + user.ljust(user_pages * 4, b"\0")
        # dynamic lock, config 0, config 1, password, PACK: factory (unlocked) values
        + bytes.fromhex("000000BD 040000FF 00050000 FFFFFFFF 00000000")
    )
    lines = [
        "Filetype: Flipper NFC device",
        "Version: 4",
        "Device type: NTAG/Ultralight",
        f"UID: {hexs(uid)}",
        "ATQA: 00 44",
        "SAK: 00",
        "Data format version: 2",
        f"NTAG/Ultralight type: NTAG{chip}",
        f"Signature: {hexs(bytes(32))}",
        f"Mifare version: 00 04 04 02 01 00 {version:02X} 03",
        *(f"{key} {i}: {val}" for i in range(3) for key, val in (("Counter", "0"), ("Tearing", "00"))),
        f"Pages total: {total}",
        f"Pages read: {total}",
        *(f"Page {i}: {hexs(memory[i * 4:i * 4 + 4])}" for i in range(total)),
        "Failed authentication attempts: 0",
    ]
    return "\n".join(lines) + "\n"


def read_url(text):
    """Decode the URL back out of a file, as a self-check."""
    data = b"".join(
        bytes.fromhex(line.split(":")[1]) for line in text.splitlines() if line.startswith("Page ")
    )[16:]
    start = data.index(b"\xD1\x01")
    length, code = data[start + 2], data[start + 4]
    prefix = next(p for p, c in PREFIXES if c == code)
    return prefix + data[start + 5:start + 4 + length].decode("ascii")


if __name__ == "__main__":
    out = Path(__file__).parent / "nfc"
    out.mkdir(exist_ok=True)
    for chip in CHIPS:
        for name, url in URLS.items():
            text = build(name, url, chip)
            assert read_url(text) == url
            (out / f"{name}_{chip}.nfc").write_text(text, newline="\n")
            print(f"{name}_{chip}.nfc -> {url}")
