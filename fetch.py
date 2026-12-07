"""Print data.json with the date of the latest MacBook repair logged in Shelf.

Reads SHELF_URL (e.g. https://shelf.mckinnon.sc) and SHELF_TOKEN from the
environment. Walks /api/v1/repairs newest first, skips cancelled jobs, looks up
each device's model and stops at the first Mac. Only the date is written out:
no device, person or fault details leave Shelf.
"""

import json
import os
import re
import sys
import urllib.request

BASE = (os.environ.get("SHELF_URL") or "https://shelf.mckinnon.sc").rstrip("/") + "/api/v1"
TOKEN = os.environ["SHELF_TOKEN"]
MAC = re.compile(os.environ.get("MODEL_PATTERN", r"mac\s?book"), re.I)
PAGE_SIZE = 100
MAX_PAGES = 10


def get(path):
    req = urllib.request.Request(
        BASE + path,
        headers={"Authorization": f"Bearer {TOKEN}", "Accept": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def is_mac(asset_id, cache={}):
    if asset_id not in cache:
        model = get(f"/devices/{asset_id}").get("deviceModel") or {}
        text = " ".join([model.get("name", ""), (model.get("type") or {}).get("name", "")])
        cache[asset_id] = bool(MAC.search(text))
    return cache[asset_id]


def main():
    for page in range(MAX_PAGES):
        data = get(f"/repairs?limit={PAGE_SIZE}&offset={page * PAGE_SIZE}")
        for repair in data["items"]:
            if repair["status"] == "CANCELLED":
                continue
            if is_mac(repair["asset"]["id"]):
                json.dump({"last_repair": repair["createdAt"]}, sys.stdout, indent=2)
                print()
                return
        if (page + 1) * PAGE_SIZE >= data["total"]:
            break
    sys.exit(f"No MacBook repair found in the latest {MAX_PAGES * PAGE_SIZE} repairs")


if __name__ == "__main__":
    main()
"""Print data.json with the date of the latest MacBook repair logged in Shelf.

Reads SHELF_URL (e.g. https://shelf.mckinnon.sc) and SHELF_TOKEN from the
environment. Walks /api/v1/repairs newest first, skips cancelled jobs, looks up
each device's model and stops at the first Mac. Only the date is written out:
no device, person or fault details leave Shelf.
"""

import json
import os
import re
import sys
import urllib.request

BASE = os.environ.get("SHELF_URL", "https://shelf.mckinnon.sc").rstrip("/") + "/api/v1"
TOKEN = os.environ["SHELF_TOKEN"]
MAC = re.compile(os.environ.get("MODEL_PATTERN", r"mac\s?book"), re.I)
PAGE_SIZE = 100
MAX_PAGES = 10


def get(path):
    req = urllib.request.Request(
        BASE + path,
        headers={"Authorization": f"Bearer {TOKEN}", "Accept": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def is_mac(asset_id, cache={}):
    if asset_id not in cache:
        model = get(f"/devices/{asset_id}").get("deviceModel") or {}
        text = " ".join([model.get("name", ""), (model.get("type") or {}).get("name", "")])
        cache[asset_id] = bool(MAC.search(text))
    return cache[asset_id]


def main():
    for page in range(MAX_PAGES):
        data = get(f"/repairs?limit={PAGE_SIZE}&offset={page * PAGE_SIZE}")
        for repair in data["items"]:
            if repair["status"] == "CANCELLED":
                continue
            if is_mac(repair["asset"]["id"]):
                json.dump({"last_repair": repair["createdAt"]}, sys.stdout, indent=2)
                print()
                return
        if (page + 1) * PAGE_SIZE >= data["total"]:
            break
    sys.exit(f"No MacBook repair found in the latest {MAX_PAGES * PAGE_SIZE} repairs")


if __name__ == "__main__":
    main()
