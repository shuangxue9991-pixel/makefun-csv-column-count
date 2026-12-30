"""Field counter for the make.fun CSV column count bounty.

Scanner semantics, restated: walk each line byte by byte with an
in-quotes flag that starts off. A double-quote flips the flag, except
that two double-quotes in a row while the flag is on are consumed as
one literal quote and leave the flag on. A comma seen while the flag
is off begins another field, so a line's field count is one plus the
number of such commas.
"""

import os


def fields_in(line):
    if 34 not in line:
        return line.count(44) + 1
    quoted = False
    separators = 0
    pos = 0
    end = len(line)
    while pos < end:
        byte = line[pos]
        if byte == 34:  # double-quote
            if quoted and pos + 1 < end and line[pos + 1] == 34:
                pos += 2
                continue
            quoted = not quoted
        elif byte == 44 and not quoted:  # comma outside quotes
            separators += 1
        pos += 1
    return separators + 1


def run():
    source = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    chosen = sorted(n for n in os.listdir(source) if n.endswith(".in"))[0]
    with open(os.path.join(source, chosen), "rb") as stream:
        payload = stream.read()
    rows = payload.split(b"\n")
    if rows and rows[-1] == b"":
        rows = rows[:-1]
    rendered = [format(fields_in(row), "d").encode() for row in rows]
    body = b"\n".join(rendered)
    if rendered:
        body += b"\n"
    destination = os.path.join(target, chosen[:-3] + ".out")
    with open(destination, "wb") as stream:
        stream.write(body)


if __name__ == "__main__":
    run()
