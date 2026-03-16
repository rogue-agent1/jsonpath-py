#!/usr/bin/env python3
"""Query JSON with dot-notation paths."""
import json, sys, argparse
def resolve(data, path):
    for key in path.split("."):
        if key.isdigit(): data = data[int(key)]
        elif key == "*":
            if isinstance(data, list): return data
            return list(data.values()) if isinstance(data, dict) else data
        else: data = data[key]
    return data
def main():
    p = argparse.ArgumentParser(); p.add_argument("path"); p.add_argument("file", nargs="?")
    a = p.parse_args()
    data = json.load(open(a.file) if a.file else sys.stdin)
    result = resolve(data, a.path)
    print(json.dumps(result, indent=2) if isinstance(result, (dict, list)) else result)
if __name__ == "__main__": main()
