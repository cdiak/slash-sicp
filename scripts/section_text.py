"""Resolve a SICP section id, and cut that section's text out of its HTML page.

  section_text.py url  <section-id> <toc.json>          print the page URL
  section_text.py text <section-id> <toc.json> < page   print the section as text

A page holds a whole section; subsections start at anchors listed in toc.json.
The text runs from the section's anchor to the next anchor of the same or a
higher level, so a section includes its subsections and a subsection stops at
its sibling. Footnotes the printed text cites are appended. Output past
SICP_MAX_LINES (default 400) is cut, and the cut is announced.
"""
import html
import json
import os
import re
import sys
import textwrap

WIDTH = 100
JUMP_MARKS = ('⇡', '⇣')


def fail(message, code):
    print(message, file=sys.stderr)
    sys.exit(code)


def find_entry(sections, sid):
    for entry in sections:
        if entry.get('id') == sid:
            return entry
    fail(f'section id not found in toc.json: {sid}', 2)


def tag_start(page, anchor):
    """Index of the '<' opening the tag that carries id="anchor", or -1."""
    at = page.find(f'id="{anchor}"')
    return page.rfind('<', 0, at) if at >= 0 else -1


def section_bounds(page, sections, entry):
    start = tag_start(page, entry['anchor'])
    if start < 0:
        fail(f'anchor {entry["anchor"]} not found in {entry["file"]}', 3)
    stops = [tag_start(page, other['anchor']) for other in sections
             if other['file'] == entry['file'] and other is not entry
             and other['depth'] <= entry['depth']]
    stops.append(page.find('<h4 class="footnotes-heading"'))
    later = [stop for stop in stops if stop > start]
    return start, min(later) if later else len(page)


def footnotes(page):
    heading = page.find('<h4 class="footnotes-heading"')
    if heading < 0:
        return {}
    parts = re.split(r'(?=<div id="FOOT\d+")', page[heading:])[1:]
    return {re.match(r'<div id="FOOT(\d+)"', part).group(1): part for part in parts}


def to_lines(fragment):
    """HTML fragment → prose lines wrapped at WIDTH, code blocks indented verbatim."""
    fragment = re.sub(r'<(script|style|nav)\b.*?</\1>', '', fragment, flags=re.S | re.I)
    code = []

    def hold(match):
        code.append(html.unescape(re.sub(r'<[^>]+>', '', match.group(1))))
        return f'\0{len(code) - 1}\0'

    fragment = re.sub(r'<pre\b[^>]*>(.*?)</pre>', hold, fragment, flags=re.S | re.I)
    fragment = re.sub(r'\s+', ' ', fragment)
    fragment = re.sub(r'<span class="(?:secnum|chapnum)">(.*?)</span>', r'\1 ', fragment)
    fragment = re.sub(r'\0(\d+)\0', r'\n\0\1\0\n', fragment)
    fragment = re.sub(r'<a class="footnote_link"[^>]*>\s*<sup>(\d+)</sup>\s*</a>', r'[^\1]', fragment)
    fragment = re.sub(r'<a class="footnote_backlink"[^>]*>\s*<sup>(\d+)</sup>\s*</a>', r'[^\1]: ', fragment)
    fragment = re.sub(r'<(?:br|hr|h[1-6]|/h[1-6]|/p|/div|/li|/dt|/dd|/tr|/blockquote|/table)\b[^>]*>',
                      '\n', fragment, flags=re.I)
    text = html.unescape(re.sub(r'<[^>]+>', '', fragment))
    lines = []
    for raw in text.split('\n'):
        held = re.fullmatch(r'\s*\0(\d+)\0\s*', raw)
        if held:
            lines.extend('    ' + row for row in code[int(held.group(1))].rstrip('\n').split('\n'))
            continue
        for mark in JUMP_MARKS:
            raw = raw.replace(mark, '')
        prose = ' '.join(raw.split())
        if prose:
            lines.extend(textwrap.wrap(prose, WIDTH, break_long_words=False, break_on_hyphens=False))
    return lines


def max_lines():
    value = os.environ.get('SICP_MAX_LINES', '400')
    if not value.isdigit() or int(value) < 1:
        fail(f'SICP_MAX_LINES must be a positive integer, got {value!r}', 1)
    return int(value)


def render(page, sections, entry):
    start, end = section_bounds(page, sections, entry)
    body = to_lines(page[start:end])
    if not body:
        fail(f'no text found for section {entry["id"]}', 3)
    limit = max_lines()
    shown = body[:limit]
    out = [f'§{entry["id"]} {entry["name"]}', entry['url'], '', *shown]
    if len(body) > limit:
        children = [s['id'] for s in sections if s.get('parent') == entry['id']]
        hint = f'narrower sections: {", ".join(children)}; ' if children else ''
        out += ['', f'[truncated: showed {limit} of {len(body)} lines; {hint}'
                    f'set SICP_MAX_LINES={len(body)} to read it all]']
    notes = footnotes(page)
    cited = dict.fromkeys(n for n in re.findall(r'\[\^(\d+)\]', '\n'.join(shown)) if n in notes)
    if cited:
        out += ['', 'Footnotes']
        for number in cited:
            out += to_lines(notes[number])
    return '\n'.join(out)


def main(argv):
    if len(argv) != 4 or argv[1] not in ('url', 'text'):
        fail(__doc__.strip().split('\n\n')[0], 1)
    _, command, sid, toc_path = argv
    with open(toc_path, encoding='utf-8') as handle:
        sections = json.load(handle)['sections']
    entry = find_entry(sections, sid)
    if command == 'url':
        print(entry['url'])
        return
    page = sys.stdin.read()
    if not page.strip():
        fail(f'empty page for section {sid}: {entry["url"]}', 3)
    print(render(page, sections, entry))


if __name__ == '__main__':
    main(sys.argv)
