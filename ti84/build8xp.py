"""Turn a TI-BASIC text file into a TI-84 Plus CE .8xp program.

Usage: python3 build8xp.py TOKENS.xml SOURCE.tib OUT.8xp NAME

TOKENS.xml is the TI-Toolkit token sheet (8X.xml). Source text uses the
calculator's display characters (→ L₁ ► ² √( ⁻ ᴇ θ etc).
"""
import sys
import xml.etree.ElementTree as ET


def load_tokens(path):
    root = ET.parse(path).getroot()
    names = {}

    def add(el, prefix=b""):
        for t in el.findall("token"):
            val = prefix + bytes([int(t.get("value")[1:], 16)])
            lang = t.findall("version")[-1].find("lang")
            cands = [lang.get("display"), lang.findtext("accessible")]
            cands += [v.text for v in lang.findall("variant")]
            for n in cands:
                if n and n not in names:
                    names[n] = val

    add(root)
    for tb in root.findall("two-byte"):
        add(tb, bytes([int(tb.get("value")[1:], 16)]))
    return names


def tokenize(src, names):
    maxlen = max(len(n) for n in names)
    out = bytearray()
    multi_in_str = []
    lines = src.rstrip("\n").split("\n")
    for ln, line in enumerate(lines, 1):
        i = 0
        in_str = False
        while i < len(line):
            for L in range(min(maxlen, len(line) - i), 0, -1):
                piece = line[i:i + L]
                # inside quotes, spell words letter by letter so e.g.
                # "DEC" stays three letters instead of a command token
                if in_str and L > 1 and any(c.isalnum() for c in piece):
                    continue
                # R² is the stats variable, not R squared: never use it
                if piece in ("R²", "r²"):
                    continue
                if piece in names:
                    break
            else:
                raise SystemExit("line %d: unknown text %r" % (ln, line[i:]))
            if not in_str and L == 1 and piece in "abcdefghijklmnopqrstuvwxyz":
                raise SystemExit("line %d: stray lowercase %r (typo?)" % (ln, line))
            if in_str and L > 1:
                multi_in_str.append((ln, piece))
            if piece == '"':
                in_str = not in_str
            out += names[piece]
            i += L
        if ln < len(lines):
            out += b"\x3f"  # newline token
    return bytes(out), multi_in_str


def build_8xp(tokens, name):
    data = len(tokens).to_bytes(2, "little") + tokens
    nm = name.upper().encode()[:8].ljust(8, b"\0")
    entry = (b"\x0d\x00" + len(data).to_bytes(2, "little") + b"\x05" + nm
             + b"\x00\x00" + len(data).to_bytes(2, "little") + data)
    comment = b"ACT math toolkit".ljust(42, b"\0")
    header = b"**TI83F*\x1a\x0a\x0a" + comment + len(entry).to_bytes(2, "little")
    chk = (sum(entry) & 0xFFFF).to_bytes(2, "little")
    return header + entry + chk


if __name__ == "__main__":
    xml, src, out, name = sys.argv[1:5]
    names = load_tokens(xml)
    toks, warn = tokenize(open(src, encoding="utf-8").read(), names)
    for ln, p in warn:
        print("note: line %d string contains token %r" % (ln, p))
    with open(out, "wb") as f:
        f.write(build_8xp(toks, name))
    print("wrote %s (%d token bytes)" % (out, len(toks)))
