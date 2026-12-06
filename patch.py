"""Reproduce the AVR firmware variants using the original V002.23 USB image."""
import argparse
import hashlib
import json
from pathlib import Path


def main():
    patches = json.loads(Path(__file__).with_name("patches.json").read_text())
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("variant", choices=patches["variants"])
    parser.add_argument("original", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    image = bytearray(args.original.read_bytes())
    if hashlib.sha256(image).hexdigest() != patches["original_sha256"]:
        parser.error("Le SHA-256 du firmware d’origine ne correspond pas à V002.23.")
    variant = patches["variants"][args.variant]
    for change in variant["changes"]:
        offset = int(change["offset"], 16)
        before = bytes.fromhex(change["before"])
        after = bytes.fromhex(change["after"])
        if len(before) != len(after) or image[offset:offset + len(before)] != before:
            parser.error("Correctif incohérent à " + change["offset"])
        image[offset:offset + len(before)] = after
    digest = hashlib.sha256(image).hexdigest()
    if digest != variant["sha256"]:
        parser.error("Le SHA-256 du résultat est incorrect.")
    try:
        with args.output.open("xb") as stream:
            stream.write(image)
    except FileExistsError:
        parser.error("Choisir un nouveau nom de fichier pour la sortie.")
    print(digest, args.output)


if __name__ == "__main__":
    main()
