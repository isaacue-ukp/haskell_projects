import statistics


def _extract_chars_in_rect(page, rect):
    raw = page.get_text('rawdict')
    chars = []
    r0, r1, r2, r3 = rect
    for b in raw['blocks']:
        if b['type'] != 0:
            continue
        for l in b['lines']:
            for s in l['spans']:
                font = s['font']
                size = s['size']
                for ch in s.get('chars', []):
                    c = ch['c']
                    x0, y0, x1, y1 = ch['bbox']
                    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
                    if r0 - 1.5 <= cx <= r2 + 1.5 and r1 - 1.5 <= cy <= r3 + 1.5:
                        chars.append((ch['origin'][0], ch['origin'][1], c, font, size))
    return chars


def chars_to_code_text(chars):
    if not chars:
        return ''
    lines = []
    for c in sorted(chars, key=lambda t: (t[1], t[0])):
        placed = False
        for ln in lines[-5:]:
            if abs(ln['y'] - c[1]) < 3.4:
                ln['chars'].append(c)
                placed = True
                break
        if not placed:
            lines.append({'y': c[1], 'chars': [c]})
    lines.sort(key=lambda ln: ln['y'])

    diffs = []
    for ln in lines:
        cs = sorted([x for x in ln['chars'] if x[2].strip()], key=lambda t: t[0])
        for a, b in zip(cs, cs[1:]):
            d = b[0] - a[0]
            sz = a[4]
            if 0.52 * sz < d < 0.68 * sz and (a[3].startswith('Menlo') or a[4] < 14):
                diffs.append(d)
    cw = statistics.median(diffs) if diffs else 11.4
    nonspace_xs = [x for ln in lines for x, y, c, f, sz in ln['chars'] if c.strip()]
    if not nonspace_xs:
        return ''
    minx = min(nonspace_xs)

    out_lines = []
    for ln in lines:
        grid = {}
        max_col = -1
        for x, y, c, f, sz in sorted(ln['chars'], key=lambda t: t[0]):
            if not c.strip():
                continue
            col = int(round((x - minx) / cw))
            # advance past collisions (e.g. accents or double-width chars)
            while col in grid:
                col += 1
            grid[col] = c
            max_col = max(max_col, col)
            if ord(c) > 0x2E80 and c not in '∈∀ℕℤℚℝ𝔹𝕃𝕍':
                # full-width CJK glyph visually spans 2 columns
                if col + 1 not in grid:
                    grid[col + 1] = ''
                max_col = max(max_col, col + 1)
        s = ''.join(grid.get(i, ' ') for i in range(max_col + 1)).rstrip()
        out_lines.append(s)
    # trim common leading blank lines, keep relative indentation
    while out_lines and not out_lines[0].strip():
        out_lines.pop(0)
    while out_lines and not out_lines[-1].strip():
        out_lines.pop()
    return '\n'.join(out_lines)


def code_text_from_rect(page, rect):
    chars = _extract_chars_in_rect(page, rect)
    return chars_to_code_text(chars)


# Math glyphs absent from DejaVu Sans Mono, rendered via LaTeX math inside Verbatim escape markers
MONO_MATH_MACRO = {
    'ℓ': 'mel',
    '∎': 'msq',
    '⊔': 'msqu',
    '⊓': 'msqc',
    '𝔹': 'mbB',
    '𝕃': 'mbL',
    '𝕍': 'mbV',
}

COMMAND_CHAR_POOL = ['@', '`', '/', '$', '&', '^', ';']


def verbatim_escape_code(code, delim='@'):
    assert delim not in code, f'escape delimiter {delim} appears in code'
    out = []
    for ch in code:
        if ch in MONO_MATH_MACRO:
            out.append(delim + MONO_MATH_MACRO[ch] + ' ')
        else:
            out.append(ch)
    return ''.join(out)


def pick_command_chars(code):
    avail = [c for c in COMMAND_CHAR_POOL if c not in code and c not in '%#\\']
    if len(avail) < 3:
        avail += ['[', ']', '(', ')']  # fallback checked by caller
        avail = [c for c in avail if c not in code and c not in '%#\\']
    return avail[0], avail[1], avail[2]
