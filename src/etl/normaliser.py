import re
from pathlib import Path


def normalize_year(year):
    if year is None:
        return ""

    s = str(year).strip()
    if not s:
        return ""

    match = re.search(r"(19|20)\d{2}", s)
    if match:
        return match.group(0)

    if re.fullmatch(r"\d{2}", s):
        return f"20{s}"

    return ""


def normalize_ticker(ticker):
    if ticker is None:
        return ""

    t = str(ticker).strip().upper()

    for suffix in (".NS", ".BO", ".BE", ".NSE", ".BSE", ".TO", ".V", ".L"):
        if t.endswith(suffix):
            t = t[:-len(suffix)]
            break

    t = re.sub(r"^(NSE|BSE|NYSE|NASDAQ|LSE|TSX)\s*[:\-]?", "", t)
    t = t.replace(" ", "")
    t = re.sub(r"[^A-Z0-9]+", "", t)

    return t


def normalize_file(input_path, output_path=None):
    input_path = Path(input_path)
    if output_path is None:
        output_path = input_path
    else:
        output_path = Path(output_path)

    if not input_path.exists():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    content = input_path.read_text(encoding="utf-8")
    normalized = content
    normalized = normalized.replace("\r\n", "\n")
    normalized = normalized.replace("\t", "    ")

    output_path.write_text(normalized, encoding="utf-8")
    return output_path


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Normalize text files and basic ticker/year values")
    parser.add_argument("input", help="Input file path")
    parser.add_argument("output", nargs="?", help="Output file path")
    args = parser.parse_args()

    normalize_file(args.input, args.output)
