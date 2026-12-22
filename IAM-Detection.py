"""Annotate Snort fast-alert source IPs with optional lab labels."""
import argparse
import ipaddress
import json
import re
import sys

SOURCE = re.compile(r"\{[^}]+\}\s+(\d{1,3}(?:\.\d{1,3}){3})(?::\d+)?\s*->")


def source_address(line):
    match = SOURCE.search(line)
    if not match:
        return None
    try:
        return str(ipaddress.IPv4Address(match.group(1)))
    except ipaddress.AddressValueError:
        return None


def load_labels(path):
    if not path:
        return {}
    with open(path, encoding="utf-8") as stream:
        labels = json.load(stream)
    if not isinstance(labels, dict):
        raise ValueError("Labels must be a JSON object")
    for address, label in labels.items():
        ipaddress.IPv4Address(address)
        if not isinstance(label, str):
            raise ValueError("Each label must be a string")
    return labels


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--alerts", required=True, help="Snort fast-alert file, or - for stdin")
    parser.add_argument("--labels", help="Optional JSON mapping IPv4 addresses to lab labels")
    args = parser.parse_args()
    try:
        labels = load_labels(args.labels)
        if args.alerts == "-":
            for line in sys.stdin:
                report(line, labels)
        else:
            with open(args.alerts, encoding="utf-8", errors="replace") as lines:
                for line in lines:
                    report(line, labels)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"Error: {exc}\n")


def report(line, labels):
    address = source_address(line)
    if address:
        print(json.dumps({"source_ip": address, "lab_label": labels.get(address),
                          "alert": line.rstrip("\r\n")}, ensure_ascii=True))


if __name__ == "__main__":
    main()
