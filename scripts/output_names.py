#!/usr/bin/env python3
"""Plan consistent translation PDF/source-ZIP names without changing any files."""

import argparse
import json
from pathlib import Path
import re
import unicodedata


def clean_field(value):
    value = unicodedata.normalize("NFC", value)
    value = re.sub(r"\s+", " ", value)
    value = "".join("-" if unicodedata.category(c).startswith("C") else c for c in value)
    return re.sub(r'[<>:"/\\|?*]', "-", value).strip()


def validate_stem(stem):
    if not stem or stem != stem.strip(" ."):
        raise ValueError("The stem must be nonempty, with no leading/trailing spaces or dots.")
    if any(unicodedata.category(c).startswith("C") for c in stem) or re.search(r'[<>:"/\\|?*]', stem):
        raise ValueError("The stem contains a Windows-forbidden character or control character.")
    reserved = {"CON", "PRN", "AUX", "NUL", "CONIN$", "CONOUT$"}
    reserved.update(f"{prefix}{digit}" for prefix in ("COM", "LPT") for digit in "123456789¹²³")
    if stem.split(".")[0].rstrip(" ").upper() in reserved:
        raise ValueError("The stem is a reserved Windows device name.")
    if stem.lower().endswith((".pdf", ".zip", ".docx", ".tex")):
        raise ValueError("Supply a stem without a file extension.")
    longest_name = stem + "_source.zip"
    if len(longest_name.encode("utf-16-le")) // 2 > 255 or len(longest_name.encode("utf-8")) > 255:
        raise ValueError("The filename exceeds 255 UTF-16 units or 255 UTF-8 bytes; the full title will not be truncated. Choose a compatible delivery location/format or explicitly agree on a different name.")
    return stem


def plan_names(journal=None, year=None, title=None, revision=None, stem=None, source_stem=None, language=None):
    if stem is not None:
        if any(value is not None for value in (journal, year, title, revision, source_stem, language)):
            raise ValueError("--stem cannot be combined with metadata fields, --source-stem, --language or --revision.")
        stem = validate_stem(unicodedata.normalize("NFC", stem))
    else:
        language = "zh" if language is None else language
        if language not in {"zh", "cn"}:
            raise ValueError("--language must be zh (default) or cn.")
        revision = 1 if revision is None else revision
        if revision < 1:
            raise ValueError("--revision must be a positive integer; the first delivery is 1.")
        if source_stem is not None:
            if any(value is not None for value in (journal, year, title)):
                raise ValueError("--source-stem cannot be combined with --journal, --year or --title.")
            base = clean_field(source_stem)
            if not base:
                raise ValueError("Supply a nonempty descriptive input filename stem.")
            if base.lower().endswith((".pdf", ".zip", ".docx", ".tex")):
                raise ValueError("Supply a source stem without a file extension.")
        else:
            journal = "unknown-journal" if journal is None else journal
            if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", journal):
                raise ValueError("Use a lowercase journal/server identifier, such as nature or biorxiv.")
            journal = {"circulation-guideline": "circulation", "european-heart-journal-guideline": "european-heart-journal"}.get(journal, journal)
            if year is not None and not re.fullmatch(r"[1-9][0-9]{3}", year):
                raise ValueError("Use a four-digit source publication year, or omit --year if unknown.")
            title = clean_field(title or "")
            if not title:
                raise ValueError("Supply the verified full original English title with --title.")
            base = f"{journal} {year or 'undated'} {title}"
        suffix = "" if revision == 1 else f"_v{revision:02d}"
        stem = validate_stem(f"{base}_{language}{suffix}")
    return {"stem": stem, "pdf": stem + ".pdf", "source_zip": stem + "_source.zip"}


def check_collisions(plan, directory):
    if directory.exists() and not directory.is_dir():
        raise ValueError("--output-dir exists but is not a directory.")
    existing = {
        unicodedata.normalize("NFC", item.name).casefold()
        for item in directory.iterdir()
    } if directory.exists() else set()
    collisions = [
        plan[key] for key in ("pdf", "source_zip")
        if unicodedata.normalize("NFC", plan[key]).casefold() in existing
    ]
    if collisions:
        raise ValueError("Existing target names: " + ", ".join(collisions) + ". Check article identity/content before choosing a revision or a distinct title.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--journal", help="Canonical journal/server identifier; default: unknown-journal")
    parser.add_argument("--year", help="Year explicitly given by the supplied source version")
    parser.add_argument("--title", help="Verified full original English title; capitalization, word order and normal spaces are preserved")
    parser.add_argument("--revision", type=int, help="Delivery revision (default: 1, omitting the suffix; 2 gives _v02)")
    parser.add_argument("--language", choices=("zh", "cn"), help="Translation language marker (default: zh; cn is accepted when requested)")
    parser.add_argument("--stem", help="Exact user-specified output stem, without an extension or any other naming arguments")
    parser.add_argument("--source-stem", help="Verified descriptive input filename stem to retain before adding the language/revision suffix, without an extension or metadata arguments")
    parser.add_argument("--output-dir", type=Path, default=Path("."), help="Directory to check for conflicting names (default: current directory)")
    args = parser.parse_args()
    try:
        plan = plan_names(args.journal, args.year, args.title, args.revision, args.stem, args.source_stem, args.language)
        check_collisions(plan, args.output_dir)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    print(json.dumps(plan, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
