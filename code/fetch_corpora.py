"""Rebuild the two language controls from public text editions into an output folder."""

import argparse
import gzip
import hashlib
from pathlib import Path
from urllib.request import Request, urlopen
from xml.etree import ElementTree

from score import norm

GERMAN = "https://www.deutschestextarchiv.de/book/download_txt/grimmelshausen_simplicissimus_1669"
FRENCH = "https://raw.githubusercontent.com/dracor-org/fredracor/b7900acea0a6474d972a8e49445ed2a9f10b6911/tei/"
PLAYS = [
    "avare",
    "bourgeois-gentilhomme",
    "amphitryon",
    "amants-magnifiques",
    "amour-medecin",
    "critique-ecole-des-femmes",
    "depit-amoureux",
    "dom-garcie-de-navarre",
]
LENGTH = 449503  # The equal-length normalization used in the original test.


def fetch(url):
    headers = {"User-Agent": "Historical cipher edition corpus verification"}
    if url == GERMAN:
        headers["Cookie"] = "verified=1"
    with urlopen(Request(url, headers=headers), timeout=40) as stream:
        return stream.read()


def rebuild(directory):
    german = fetch(GERMAN)
    if (
        hashlib.sha256(german).hexdigest()
        != "31cafff8e30f1dbc10db54a9d030e0b7b8746f080154ff9696a45144bd454f96"
    ):
        raise ValueError("DTA source differs from the original download")
    speech = []
    ns = {"t": "http://www.tei-c.org/ns/1.0"}
    for title in PLAYS:
        root = ElementTree.fromstring(fetch(FRENCH + "moliere-" + title + ".xml"))
        for path in (".//t:sp/t:p", ".//t:sp/t:l"):
            speech.extend(
                "".join(element.itertext()) for element in root.findall(path, ns)
            )
    directory.mkdir(parents=True, exist_ok=True)
    for tag, original, digest in (
        (
            "de",
            german.decode(),
            "74fc4a9a1b960e4e98032d2bfcaad371643b6f6473d2272d1ec019f09ade0168",
        ),
        (
            "fr",
            " ".join(speech),
            "ad53afab5d1f4247b0d1d99569142a9dae2bff5637b045677cda83be1d3a6664",
        ),
    ):
        normalized = norm(original)[:LENGTH].encode("ascii")
        if hashlib.sha256(normalized).hexdigest() != digest:
            raise ValueError(f"{tag}: reconstructed corpus differs")
        (directory / (tag + ".txt.gz")).write_bytes(gzip.compress(normalized, mtime=0))
        print(tag, len(normalized), digest)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output_directory", type=Path)
    rebuild(parser.parse_args().output_directory)
