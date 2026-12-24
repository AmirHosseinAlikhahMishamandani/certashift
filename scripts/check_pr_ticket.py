"""Require explicit open same-repository issue references in pull-request bodies.

Run on pull_request, not pull_request_target; never evaluate user-supplied text.
"""
import json
import os
import re
import sys
from urllib.error import HTTPError
from urllib.parse import quote
from urllib.request import Request, urlopen

REFERENCE = re.compile(r"(?im)^\s*(?:closes?|fix(?:es)?|resolves?|refs?)\s+#([1-9][0-9]*)\b")

def validate(body, lookup):
    numbers = sorted({int(n) for n in REFERENCE.findall(body or "")})
    if not numbers:
        raise ValueError("Link an open CertaShift issue on its own line: Closes #N or Refs #N.")
    for number in numbers:
        issue = lookup(number)
        if issue.get("state") != "open" or "pull_request" in issue:
            raise ValueError(f"#{number} must be an open issue, not another pull request.")
    return numbers

def main():
    if os.environ.get("GITHUB_EVENT_NAME") != "pull_request":
        print("Not a pull-request event; ticket validation not applicable.")
        return 0
    with open(os.environ["GITHUB_EVENT_PATH"], encoding="utf-8") as f:
        event = json.load(f)
    repo = os.environ["GITHUB_REPOSITORY"]
    api = os.environ["GITHUB_API_URL"].rstrip("/")
    def lookup(number):
        request = Request(f"{api}/repos/{quote(repo, safe='/')}/issues/{number}", headers={
            "Accept": "application/vnd.github+json",
            "Authorization": "Bearer " + os.environ["GITHUB_TOKEN"],
            "User-Agent": "certashift-work-item-check",
            "X-GitHub-Api-Version": "2022-11-28",
        })
        try:
            with urlopen(request, timeout=15) as response:
                return json.load(response)
        except HTTPError as exc:
            raise ValueError(f"Unable to validate issue #{number} (HTTP {exc.code}).") from exc
    try:
        numbers = validate(event["pull_request"].get("body"), lookup)
    except (ValueError, OSError) as exc:
        print(f"Ticket check failed: {exc}", file=sys.stderr)
        return 1
    print("Linked open issues:", ", ".join(f"#{n}" for n in numbers))
    return 0

if __name__ == "__main__":
    sys.exit(main())
