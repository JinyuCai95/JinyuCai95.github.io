"""Write the two citation files consumed by the Scholar workflow."""

import json
import os
import time
from datetime import datetime
from pathlib import Path

from scholarly import ProxyGenerator, scholarly


def fetch_author(scholar_id, attempts=100, delay=600):
    """Retry temporary failures without publishing an incomplete profile."""
    for attempt in range(1, attempts + 1):
        try:
            proxy = ProxyGenerator()
            proxy.FreeProxies()
            scholarly.use_proxy(proxy)
            author = scholarly.search_author_id(scholar_id)
            scholarly.fill(author, sections=["basics", "indices", "counts", "publications"])
            if "publications" not in author or author.get("citedby") is None:
                raise ValueError("Incomplete Scholar profile")
            return author
        except Exception as error:
            print(f"Attempt {attempt}/{attempts} failed: {type(error).__name__}", flush=True)
            if attempt == attempts:
                raise
            time.sleep(delay)


def write_results(author, directory):
    """Keep the existing JSON schema for both the full profile and the badge."""
    profile = dict(author)
    profile["updated"] = str(datetime.now())
    profile["publications"] = {p["author_pub_id"]: p for p in author["publications"]}
    badge = {"schemaVersion": 1, "label": "citations", "message": str(author["citedby"])}

    directory.mkdir(parents=True, exist_ok=True)
    for filename, data in [("gs_data.json", profile), ("gs_data_shieldsio.json", badge)]:
        (directory / filename).write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    profile = fetch_author(os.environ["GOOGLE_SCHOLAR_ID"])
    write_results(profile, Path(__file__).parent / "results")
