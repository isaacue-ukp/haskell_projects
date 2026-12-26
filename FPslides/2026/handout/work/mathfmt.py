import re

SYM_MAP = {
    'α': r'\alpha', 'β': r'\beta', 'γ': r'\gamma', 'δ': r'\delta', 'ε': r'\epsilon',
    'ζ': r'\zeta', 'η': r'\eta', 'θ': r'\theta', 'ι': r'\iota', 'κ': r'\kappa',
    'λ': r'\lambda', 'μ': r'\mu', 'ν': r'\nu', 'ξ': r'\xi', 'π': r'\pi',
    'ρ': r'\rho', 'σ': r'\sigma', 'τ': r'\tau', 'υ': r'\upsilon', 'φ': r'\phi',
    'χ': r'\chi', 'ψ': r'\psi', 'ω': r'\omega', 'Γ': r'\Gamma', 'Δ': r'\Delta',
    'Θ': r'\Theta', 'Λ': r'\Lambda', 'Ξ': r'\Xi', 'Π': r'\Pi', 'Σ': r'\Sigma',
    'Υ': r'\Upsilon', 'Φ': r'\Phi', 'Ψ': r'\Psi', 'Ω': r'\Omega', 'ℓ': r'\ell',
    'ℕ': r'\mathbb{N}', '𝔹': r'\mathbb{B}', 'ℤ': r'\mathbb{Z}', 'ℚ': r'\mathbb{Q}',
    'ℝ': r'\mathbb{R}', 'ℂ': r'\mathbb{C}', '𝕃': r'\mathbb{L}', '𝕍': r'\mathbb{V}',
    '𝕊': r'\mathbb{S}', '𝕋': r'\mathbb{T}', '𝔸': r'\mathbb{A}', 'ℙ': r'\mathbb{P}',
    '⊕': r'\oplus', '⊗': r'\otimes', '⊙': r'\odot', '⊖': r'\ominus',
    '⊔': r'\sqcup', '⊓': r'\sqcap', '⊎': r'\uplus',
    '◁': r'\triangleleft', '▷': r'\triangleright', '▸': r'\triangleright',
    '→': r'\to', '←': r'\leftarrow', '↔': r'\leftrightarrow', '↦': r'\mapsto',
    '⇒': r'\Rightarrow', '⇐': r'\Leftarrow', '⇔': r'\Leftrightarrow', '⇓': r'\Downarrow',
    '⇑': r'\Uparrow', '↑': r'\uparrow', '↓': r'\downarrow', '↗': r'\nearrow', '↘': r'\searrow',
    '≡': r'\equiv', '≢': r'\not\equiv', '≠': r'\neq', '≈': r'\approx', '∼': r'\sim',
    '≤': r'\le', '≥': r'\ge', '≺': r'\prec', '≻': r'\succ',
    '×': r'\times', '÷': r'\div', '−': '-', '∗': '*', '⋆': r'\star',
    '·': r'\cdot', '∘': r'\circ', '◦': r'\circ', '⋅': r'\cdot',
    '∀': r'\forall', '∃': r'\exists', '∧': r'\land', '∨': r'\lor', '¬': r'\neg',
    '∈': r'\in', '∉': r'\notin', '⊆': r'\subseteq', '⊂': r'\subset', '⊃': r'\supset',
    '∪': r'\cup', '∩': r'\cap', '∅': r'\emptyset', '∞': r'\infty', '∎': r'\square',
    '∑': r'\sum', '∏': r'\prod', '⊥': r'\bot', '⊤': r'\top', '⊢': r'\vdash',
    '⊨': r'\models', '⌊': r'\lfloor', '⌋': r'\rfloor', '⌈': r'\lceil', '⌉': r'\rceil',
    '…': r'\dots', '△': r'\triangle', '∇': r'\nabla', '∫': r'\int', '√': r'\surd',
}

EN_KEYWORDS = {'where', 'if', 'then', 'else', 'case', 'of', 'otherwise', 'let', 'in', 'with', 'data', 'module'}
MATH_KEYWORDS_ROMAN = {'Int', 'Bool', 'Set', 'Nat', 'True', 'False', 'Maybe', 'Just', 'Nothing', 'Char', 'String', 'Float', 'Double'}
LATEX_SPECIALS = {'$': r'\$', '%': r'\%', '#': r'\#', '&': r'\&', '_': r'\_', '{': r'\{', '}': r'\}'}


def escape_text(s):
    rep = dict(LATEX_SPECIALS, **{'~': r'\textasciitilde{}', '^': r'\textasciicircum{}', '\\': r'\textbackslash{}'})
    return ''.join(rep.get(c, c) for c in s)


def piece_for_word(w, font):
    if font.startswith('CMSS') and not font.startswith('CMSSI'):
        if w in EN_KEYWORDS:
            return r'\text{' + w + '}'
        return r'\mathrm{' + w + '}'
    return r'\mathit{' + w + '}'


def chunk_to_latex(chunk, font):
    if chunk.startswith('WIDE:'):
        inner = chunk[5:]
        inner_tex = chunk_to_latex(inner, 'CMSY10') if inner else ''
        return r'\widetilde{' + inner_tex + '}' if inner_tex else ''
    chunk = chunk.replace('̸', '').replace('\x01', '')
    if not chunk:
        return ''
    if chunk == '/':
        return '/'
    if re.fullmatch(r'[+\-=*:|&<>?!.]+', chunk):
        return chunk
    pieces = []
    for m in re.finditer(r'[A-Za-z]+|[0-9]+|.', chunk, re.S):
        seg = m.group(0)
        if seg.isascii() and seg.isalpha():
            if len(seg) >= 2:
                pieces.append(piece_for_word(seg, font))
            else:
                pieces.append(seg)
        elif seg.isascii() and seg.isdigit():
            pieces.append(seg)
        elif seg == '′':
            pieces.append("'")
        elif seg in SYM_MAP:
            pieces.append(SYM_MAP[seg])
        elif seg in LATEX_SPECIALS:
            pieces.append(LATEX_SPECIALS[seg])
        elif seg in '()[]|<>+-=:.,!?;/%':
            pieces.append(seg)
        else:
            if ord(seg) > 0x2E80 and not seg.isascii():
                pieces.append(r'\text{' + escape_text(seg) + '}')
            else:
                pieces.append(seg)
    out = ''
    for i, p in enumerate(pieces):
        if i > 0 and re.search(r'\\[a-zA-Z]+$', out) and re.match(r'[A-Za-z]', p):
            out += ' '
        out += p
    return out


def origin_y(s):
    o = s.get('origin')
    return o[1] if isinstance(o, (list, tuple)) and len(o) >= 2 else s['bbox'][3]


def span_base_size(spans):
    from collections import Counter
    cnt = Counter()
    for s in spans:
        if s['text'].strip():
            cnt[round(s['size'], 1)] += len(s['text'].strip())
    return cnt.most_common(1)[0][0] if cnt else 10.9


def script_kind(s, base_size, base_origin_y):
    if s['size'] >= base_size * 0.85:
        return 'base'
    return 'sup' if origin_y(s) < base_origin_y - 0.8 else 'sub'


def preprocess_neq(spans):
    src = [dict(s) for s in spans]
    solidus_xs = [(s['bbox'][0] + s['bbox'][2]) / 2 for s in src if '̸' in s['text']]
    out = []
    for s in src:
        if '̸' in s['text']:
            nt = s['text'].replace('̸', '')
            if nt.strip():
                out.append(dict(s, text=nt))
            continue
        if s['text'].strip() == '=' and any(abs(s['bbox'][0] - sx) < 20 for sx in solidus_xs):
            out.append(dict(s, text='≠', font='CMSY10'))
        else:
            out.append(s)
    return [s for s in out if s['text'].strip()]


def merge_operator_tokens(tokens):
    merged = []
    for t in tokens:
        if t == "'" and merged:
            merged[-1] = merged[-1] + "'"
        elif t in ('+', '*', ':', '|') and merged and merged[-1] == t:
            merged[-1] = merged[-1] + t
        else:
            merged.append(t)
    return merged


def is_plain_op_token(t):
    if t in ('=', '+', '-', '*', '++', '::', '<', '>', '|', '/', '//'):
        return True
    prefixes = (r'\oplus', r'\otimes', r'\odot', r'\to', r'\leftarrow', r'\equiv', r'\le', r'\ge', r'\neq', r'\times', r'\cdot', r'\circ', r'\land', r'\lor', r'\cup', r'\cap', r'\subset', r'\in', r'\widetilde')
    return t.startswith(prefixes)


def join_chunks(tokens):
    tokens = merge_operator_tokens(tokens)
    res = ''
    prev = None
    for t in tokens:
        if prev is None:
            res = t
        else:
            if t.startswith(('^', '_')) or t.startswith('/'):
                sep = ''
            elif t in (',', '.', ')', ']', ';') or prev in ('(', '[', '{'):
                sep = ''
            elif is_plain_op_token(t) or is_plain_op_token(prev):
                sep = ' '
            elif prev.startswith('\\text{') and t.startswith('\\text{'):
                sep = r'\ '
            else:
                sep = r'\ '
            res += sep + t
        prev = t
    return res


def translate_just(raw):
    s = raw.strip()
    m = re.match(r'^(?:def\.|definition)\s+of\s+(.+)$', s, re.I)
    if m:
        return m.group(1).strip() + ' 的定义'
    m2 = re.match(r'^(associativity|commutativity) of ([A-Za-z0-9+]+)$', s, re.I)
    if m2:
        kind = '结合律' if m2.group(1).lower().startswith('assoc') else '交换律'
        return m2.group(2) + ' 的' + kind
    common = {
        'accumulation lemma': '累积引理',
        'identity lemma': '恒等引理',
        'map distributivity': 'map 分配律',
        'definition of h on singleton': 'h 在单元素列表上的定义',
        'map and reduce promotion': 'map 与归约提升律',
        'promotion lemma': '提升引理',
        'fusion law': '融合律',
        'induction hypothesis': '归纳假设',
        'by induction': '由归纳法',
        'by assumption': '由假设',
        'assumption': '假设',
        'specification': '规约',
        'property': '性质',
        'lemma': '引理',
        'property of right-to-left reduction': '自右向左归约的性质',
        'arithmetic property': '算术性质',
        'η expansion': 'eta 展开',
        'eta expansion': 'eta 展开',
        'h is a homomorphism': 'h 是同态',
    }
    if s.lower() in common:
        return common[s.lower()]
    if s.lower() in {k.lower(): k for k in common}:
        pass
    for k, v in common.items():
        if s.lower() == k.lower():
            return v
    return s


def inner_justification_tex(spans):
    spans = sorted(spans, key=lambda s: s['bbox'][0])
    # apply combine neq within justification too
    segs = []
    for s in spans:
        t = re.sub(r'[\x00-\x08\x0b-\x1f\x7f]+', '', s['text'])
        if not t.strip():
            continue
        is_math = s['font'].startswith(('CMSY', 'CMMI')) or any(ch in SYM_MAP for ch in t if not ch.isalnum() and ch not in '()[]-.,/=')
        if is_math:
            if segs and segs[-1][0] == 'math':
                segs[-1][1].append(s)
            else:
                segs.append(['math', [s]])
        else:
            if segs and segs[-1][0] == 'text':
                gap = s['bbox'][0] - segs[-1][2]
                txt = t.strip() if gap <= 0.5 else ' ' + t.strip()
                segs[-1][1] += txt
                segs[-1][2] = s['bbox'][2]
            else:
                segs.append(['text', t.strip(), s['bbox'][2]])
    parts = []
    for seg in segs:
        if seg[0] == 'text':
            raw = re.sub(r'\s+', ' ', seg[1]).strip()
            if raw:
                parts.append(r'\text{' + escape_text(translate_just(raw)) + '}')
        else:
            m = spans_to_math(seg[1])
            if m:
                parts.append(m)
    return r'\, '.join(parts)


def merge_overprint_tildes(spans):
    spans = [dict(s) for s in spans]
    removed = set()
    for i, s in enumerate(spans):
        st = s['text'].strip()
        if st not in ('˜', '~', '∼'):
            continue
        cx = (s['bbox'][0] + s['bbox'][2]) / 2
        best_j = None
        best_dist = 99.0
        for j, o in enumerate(spans):
            if i == j or j in removed:
                continue
            ot = o['text'].strip()
            if not ot or ot.startswith('WIDE:'):
                continue
            ox0, ox1 = o['bbox'][0], o['bbox'][2]
            ocx = (ox0 + ox1) / 2
            ov = min(s['bbox'][2], ox1) - max(s['bbox'][0], ox0)
            if ov > 1.0 or abs(cx - ocx) < 4.5:
                # only merge with operator-like spans
                if o['font'].startswith('CMSY') or re.fullmatch(r'[+*\w+]*\++', ot):
                    dist = abs(cx - ocx)
                    if dist < best_dist:
                        best_dist = dist
                        best_j = j
        if best_j is not None:
            o = spans[best_j]
            spans[best_j] = dict(o, text='WIDE:' + o['text'].strip())
            removed.add(i)
    return [sp for k, sp in enumerate(spans) if k not in removed]


def spans_to_math(spans):
    spans = [s for s in spans if s.get('text') and s['text'].strip()]
    if not spans:
        return ''
    spans = preprocess_neq(spans)
    spans = merge_overprint_tildes(spans)
    base_size = span_base_size(spans)
    origins = sorted(origin_y(s) for s in spans if abs(s['size'] - base_size) < 1.0)
    base_origin_y = origins[len(origins) // 2] if origins else origin_y(spans[0])

    spans = sorted(spans, key=lambda s: s['bbox'][0])
    groups = []
    for s in spans:
        kind = script_kind(s, base_size, base_origin_y)
        x0, x1 = s['bbox'][0], s['bbox'][2]
        if kind != 'base' and groups and groups[-1][0] == kind and x0 - groups[-1][2] < 4.0:
            groups[-1][1].append(s)
            groups[-1][2] = max(groups[-1][2], x1)
        else:
            groups.append([kind, [s], x1])

    tokens = []
    for kind, ss, _ in groups:
        if kind == 'base':
            for s in ss:
                for ch in re.findall(r'\S+', s['text']):
                    tok = chunk_to_latex(ch, s['font'])
                    if tok:
                        tokens.append(tok)
        else:
            parts = []
            for s in ss:
                for ch in re.findall(r'\S+', s['text']):
                    if ch == '′' and kind == 'sup':
                        parts.append(r'\prime')
                    else:
                        t = chunk_to_latex(ch, s['font'])
                        if t:
                            parts.append(t)
            body = ' '.join(parts)
            if body:
                tokens.append(('_{' + body + '}') if kind == 'sub' else ('^{' + body + '}'))

    res = join_chunks(tokens)
    while re.search(r'_\{([^{}]*)\}\s*_\{([^{}]*)\}', res):
        res = re.sub(r'_\{([^{}]*)\}\s*_\{([^{}]*)\}', lambda m: '_{' + m.group(1) + m.group(2) + '}', res)
    while re.search(r'\^\{([^{}]*)\}\s*\^\{([^{}]*)\}', res):
        res = re.sub(r'\^\{([^{}]*)\}\s*\^\{([^{}]*)\}', lambda m: '^{' + m.group(1) + m.group(2) + '}', res)
    return res


def row_to_math(spans):
    spans = sorted([s for s in spans if s['text'].strip()], key=lambda s: s['bbox'][0])
    out_parts = []
    buf = []
    i = 0
    while i < len(spans):
        s = spans[i]
        is_open = '{' in s['text'] and s['font'].startswith('CMSY')
        if is_open:
            close_idx = None
            depth = 1
            for j in range(i + 1, len(spans)):
                sj = spans[j]
                if '{' in sj['text'] and sj['font'].startswith('CMSY'):
                    depth += 1
                if '}' in sj['text'] and sj['font'].startswith('CMSY'):
                    depth -= 1
                    if depth == 0:
                        close_idx = j
                        break
            if close_idx is not None:
                if buf:
                    m = spans_to_math(buf)
                    if m:
                        out_parts.append(('math', m))
                    buf = []
                inner_tex = r'\{\, ' + inner_justification_tex(spans[i + 1:close_idx]) + r' \,\}'
                out_parts.append(('just', inner_tex))
                i = close_idx + 1
                continue
        buf.append(s)
        i += 1
    if buf:
        m = spans_to_math(buf)
        if m:
            out_parts.append(('math', m))

    res = ''
    prev_kind = None
    for kind, p in out_parts:
        if not res:
            res = p
        else:
            if kind == 'just':
                sep = r'\quad '
            elif prev_kind == 'just':
                sep = r'\,'
            elif p.startswith((',', '.', ')', ']')):
                sep = ''
            else:
                sep = ' '
            res += sep + p
        prev_kind = kind
    return res


def visual_rows_from_spans(spans, y_tol=4.6):
    items = [s for s in spans if s['text'].strip()]
    items = merge_overprint_tildes(items)
    items.sort(key=lambda s: ((s['bbox'][1] + s['bbox'][3]) / 2, s['bbox'][0]))
    rows = []
    for s in items:
        oy = origin_y(s)
        cy = (s['bbox'][1] + s['bbox'][3]) / 2
        is_small = s['size'] < 8.8
        best = None
        for r in rows[-8:]:
            tol = 7.2 if is_small else y_tol
            if abs(r['oy'] - oy) <= tol or abs(r['cy'] - cy) <= (4.8 if is_small else 2.5):
                best = r
                break
        if best is not None:
            best['spans'].append(s)
            large_oys = [origin_y(x) for x in best['spans'] if x['size'] >= 9.2]
            if large_oys:
                large_oys.sort()
                best['oy'] = large_oys[len(large_oys) // 2]
        else:
            rows.append({'cy': cy, 'oy': oy, 'spans': [s]})
    for r in rows:
        base_oys = [origin_y(x) for x in r['spans'] if x['size'] >= 9.2]
        oys = base_oys or [origin_y(x) for x in r['spans']]
        oys.sort()
        r['sort_y'] = oys[len(oys) // 2]
    rows.sort(key=lambda r: r['sort_y'])
    return [sorted(r['spans'], key=lambda s: s['bbox'][0]) for r in rows]


def compact_arrows(tex):
    if not tex or ('\\to' not in tex and '\\leftarrow' not in tex and '\\rightarrow' not in tex):
        return tex

    def rep(m):
        arrow = m.group(1)
        slashes = m.group(2)
        if len(slashes) == 2:
            inner = r'\mkern-16mu/\mkern-3mu/' if arrow == r'\leftarrow' else r'\mkern-21mu/\mkern-3mu/'
        else:
            inner = r'\mkern-17mu/' if arrow == r'\leftarrow' else r'\mkern-21mu/'
        return r'\mathrel{' + arrow + inner + '}'

    return re.sub(r'(\\to|\\rightarrow|\\leftarrow)(?:\\,|\\ |\\s)*(//|/)', rep, tex)


def _math_rows_to_latex_inner(rows):
    rows = [[s for s in r if s['text'].strip()] for r in rows]
    rows = [r for r in rows if r]
    if not rows:
        return ''
    row_eqs = []
    for r in rows:
        eqi = next((i for i, s in enumerate(r) if s['text'].strip() == '=' and s['size'] > 8.5), None)
        row_eqs.append(eqi)
    eq_xs = sorted(r[eqi]['bbox'][0] for r, eqi in zip(rows, row_eqs) if eqi is not None)
    use_align = False
    anchor = 0.0
    if len(eq_xs) >= 2:
        med = eq_xs[len(eq_xs) // 2]
        close = [x for x in eq_xs if abs(x - med) < 45]
        if len(close) >= 2:
            use_align = True
            anchor = sum(close) / len(close)

    lines = []
    if use_align:
        for r, eq_i in zip(rows, row_eqs):
            if eq_i is not None:
                lhs = spans_to_math(r[:eq_i])
                rhs = row_to_math(r[eq_i + 1:])
                if lhs:
                    lines.append(lhs + r' &= ' + (rhs or ''))
                else:
                    lines.append(r'&= ' + (rhs or ''))
            else:
                t = row_to_math(r)
                x_first = r[0]['bbox'][0]
                if t:
                    if x_first < anchor - 20:
                        lines.append(t + r' &')
                    else:
                        lines.append(r'&\quad ' + t)
        if not lines:
            return ''
        return r'\begin{aligned}' + r' \\ '.join(lines) + r'\end{aligned}'
    else:
        parts = [row_to_math(r) for r in rows]
        parts = [p for p in parts if p]
        if not parts:
            return ''
        if len(parts) == 1:
            return parts[0]
        return r'\begin{aligned}' + r' \\ '.join('&' + p for p in parts) + r'\end{aligned}'


def math_rows_to_latex(rows):
    return compact_arrows(_math_rows_to_latex_inner(rows))
