#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Remove em/en dashes (the AI tell) from a markdown file, context-aware.
   Keeps ASCII compound hyphens (One Health, five-year) - those are normal English."""
import re, sys, io

def fix_line(line):
    is_header = line.lstrip().startswith('#')
    # number ranges: 479–660 / 60–80% / 5-7 min written with en/em dash -> "to"
    line = re.sub(r'(\d)\s*[—–]\s*(\d)', r'\1 to \2', line)
    if is_header:
        # headers: use a middot separator, not a dash
        line = re.sub(r'\s*[—–]\s*', ' \u00B7 ', line)
        return line
    # spaced dash acting as a pause -> comma (em-dash == strong comma)
    line = re.sub(r'\s+[—–]\s+', ', ', line)
    # any dash still attached to a word -> comma
    line = line.replace('—', ', ').replace('–', ', ')
    # tidy artefacts
    line = re.sub(r',\s*,', ',', line)
    line = re.sub(r'\s+,', ',', line)
    line = re.sub(r',\s*\.', '.', line)
    line = re.sub(r'  +', ' ', line)
    line = re.sub(r',\s*:', ':', line)
    return line

path = sys.argv[1]
txt = io.open(path, encoding='utf-8').read()
out = "\n".join(fix_line(l) for l in txt.split("\n"))
io.open(path, "w", encoding='utf-8').write(out)
print(f"{path}: em-dash now {out.count(chr(8212))}, en-dash now {out.count(chr(8211))}")
