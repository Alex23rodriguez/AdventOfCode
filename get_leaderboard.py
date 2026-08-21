from argparse import ArgumentParser
from datetime import datetime
from pathlib import Path

import requests
from bs4 import BeautifulSoup
from markdownify import markdownify as md

if __name__ == "__main__":
    # parse arguments
    parser = ArgumentParser()
    parser.add_argument("year", type=int)

    args = parser.parse_args()

    # get problem
    url = f"https://adventofcode.com/{args.year}/leaderboard/private/view/1116143"
    print(url)
    cookie = input("Provide session cookie: ").strip('"')
    headers = {"Cookie": f"session={cookie}"}
    r = requests.get(url, headers=headers)

    assert r.status_code == 200, f"request failed with code {r.status_code}"

    # write into files
    p = Path(f"{args.year}/leaderboard/{datetime.now().strftime('%Y-%m-%d_%H:%M')}")
    p.mkdir(parents=True, exist_ok=True)

    (p / "tmp.md").write_text(md(r.text))

    soup = BeautifulSoup(r.text, "html.parser")

    (p / "tmp.html").write_text(str(soup))
