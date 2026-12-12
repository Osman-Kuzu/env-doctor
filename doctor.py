import argparse


def read_keys(path):
    values = {}
    with open(path, encoding="utf-8") as file:
        for raw in file:
            line = raw.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            values[key.strip()] = value.strip()
    return values


def compare(example, actual):
    missing = sorted(set(example) - set(actual))
    empty = sorted(key for key in example if key in actual and not actual[key])
    unknown = sorted(set(actual) - set(example))
    return missing, empty, unknown


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("example")
    parser.add_argument("actual")
    args = parser.parse_args()
    missing, empty, unknown = compare(read_keys(args.example), read_keys(args.actual))
    for label, values in (("missing", missing), ("empty", empty), ("unknown", unknown)):
        for value in values:
            print(f"{label}: {value}")
    return 1 if missing or empty or unknown else 0


if __name__ == "__main__":
    raise SystemExit(main())
