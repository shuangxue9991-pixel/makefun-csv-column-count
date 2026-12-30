import os


def count_fields(line):
    # Splitting at every double-quote gives pieces that alternate between
    # outside quotes (even indexes) and inside quotes (odd indexes).
    # A doubled quote inside quotes becomes an empty piece between two
    # toggles, which nets out to staying inside, exactly as the scanner
    # that consumes both quotes as one literal quote does.
    pieces = line.split(b'"')
    commas = 0
    for index in range(0, len(pieces), 2):
        commas += pieces[index].count(b",")
    return commas + 1


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = sorted(name for name in os.listdir(input_dir) if name.endswith(".in"))
    name = names[0]
    with open(os.path.join(input_dir, name), "rb") as handle:
        data = handle.read()
    lines = data.split(b"\n")
    if lines and lines[-1] == b"":
        lines.pop()
    answers = [str(count_fields(line)).encode("ascii") for line in lines]
    output = b"\n".join(answers) + b"\n" if answers else b""
    out_name = name[:-3] + ".out"
    with open(os.path.join(output_dir, out_name), "wb") as handle:
        handle.write(output)


if __name__ == "__main__":
    main()
