import json
import re
import sys


def parse(text: str) -> dict:
    passed = 0
    failed = 0
    match = re.search(r"(\d+) failed", text)
    if match:
        failed = int(match.group(1))
    match = re.search(r"(\d+) passed", text)
    if match:
        passed = int(match.group(1))
    return {"passed": passed, "failed": failed}


if __name__ == "__main__":
    content = sys.stdin.read()
    print(json.dumps(parse(content)))
