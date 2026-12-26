import json
import math
import re
from collections import Counter
import itertools
CROP_SEQ = itertools.count(1)
from pathlib import Path

import pymupdf
import codefmt
import mathfmt
from pypdf import PdfReader
import logging

logging.getLogger('pypdf').setLevel(logging.ERROR)

ROOT = Path(__file__).resolve().parents[4]
SRC_DIR = ROOT / 'FPslides/2026/slides/_agda'
OUT_DIR = ROOT / 'FPslides/2026/handout'
ASSETS = OUT_DIR / 'assets'
WORK = OUT_DIR / 'work'
ASSETS.mkdir(parents=True, exist_ok=True)
WORK.mkdir(parents=True, exist_ok=True)

CHAPTERS = [
    (16, 'ch16_intro.pdf', 'beamer', '计算式编程导论', 'Introduction to Calculational Programming'),
    (17, 'ch17_agda_basics.pdf', 'ppt', 'Agda 基础', 'Basics of Agda'),
    (18, 'ch18_agda_nat.pdf', 'ppt', 'Agda 中的自然数', 'Natural Numbers in Agda'),
    (19, 'ch19_agda_list.pdf', 'ppt', 'Agda 中的列表', 'Lists in Agda'),
    (20, 'ch20_internal.pdf', 'ppt', '内部验证', 'Internal Verification'),
    (21, 'ch21_equality.pdf', 'ppt', '等式理论', 'Equality Theory'),
    (22, 'ch22_placeholder', 'beamer', 'Bird–Meertens 形式化（BMF）', 'Bird Meertens Formalism (BMF)'),
]
CHAPTERS = [
    (16, 'ch16_intro.pdf', 'beamer', '计算式编程导论', 'Introduction to Calculational Programming'),
    (17, 'ch17_agda_basics.pdf', 'ppt', 'Agda 基础', 'Basics of Agda'),
    (18, 'ch18_agda_nat.pdf', 'ppt', 'Agda 中的自然数', 'Natural Numbers in Agda'),
    (19, 'ch19_agda_list.pdf', 'ppt', 'Agda 中的列表', 'Lists in Agda'),
    (20, 'ch20_internal.pdf', 'ppt', '内部验证', 'Internal Verification'),
    (21, 'ch21_equality.pdf', 'ppt', '等式理论', 'Equality Theory'),
    (22, 'Ch22.pdf', 'beamer', 'Bird–Meertens 形式化（BMF）', 'Bird Meertens Formalism (BMF)'),
    (23, 'Ch23_BMF_agda.pdf', 'ppt', '序列理论概述（in Agda）', 'Theory of Lists (in Agda)'),
    (24, 'Ch24.pdf', 'beamer', '同态', 'Homomorphism'),
    (25, 'Ch25.pdf', 'beamer', '融合与元组化', 'Fusion and Tupling'),
    (26, 'Ch26.pdf', 'beamer', '展开（unfold）', 'Unfold'),
    (27, 'Ch27.pdf', 'beamer', '自动并行化', 'Automatic Parallelization'),
    (28, 'Ch28.pdf', 'beamer', '最大标记问题', 'Maximum Marking Problems'),
]

MONTHS = {
    'January': 1, 'February': 2, 'March': 3, 'April': 4, 'May': 5, 'June': 6,
    'July': 7, 'August': 8, 'September': 9, 'October': 10, 'November': 11, 'December': 12,
}

STOP = set('the of to and in is a an are for on by if it that as we can be this from with not or into given when then let using have has be used such only all any each two three one do does defined denoted called written suppose consider show prove what how why which where following follows below above type function program list lists'.split())
EN_PROSE_WORDS = STOP | set('compute computeing compute computing way way. method mark marked marking adjacent adjacency continuous continuously sorts sort sort red blue yellow maximum maximum. minimal minimum color colours elements element number sums even odd feasible calculate calculating calculation follows idea definition theorem lemma corollary proof example examples exercise exercises homework answer question note remark given define defined show derive deriving derivation equations equation program programs lists stream streams infinite natural numbers boolean functions function recursive recursion pattern matching implicit explicit argument arguments type types parameter parameters test equality equivalent equivalence relation relations monoid semigroup group commutative associative identity id unit value values input output size length map fold foldr unfold hom homomorphism fusion tupling'.split())

SYM_MAP = {
    'α': r'\alpha', 'β': r'\beta', 'γ': r'\gamma', 'δ': r'\delta', 'ε': r'\epsilon',
    'ζ': r'\zeta', 'η': r'\eta', 'θ': r'\theta', 'ι': r'\iota', 'κ': r'\kappa',
    'λ': r'\lambda', 'μ': r'\mu', 'ν': r'\nu', 'ξ': r'\xi', 'π': r'\pi',
    'ρ': r'\rho', 'σ': r'\sigma', 'τ': r'\tau', 'υ': r'\upsilon', 'φ': r'\phi',
    'χ': r'\chi', 'ψ': r'\psi', 'ω': r'\omega', 'Γ': r'\Gamma', 'Δ': r'\Delta',
    'Θ': r'\Theta', 'Λ': r'\Lambda', 'Ξ': r'\Xi', 'Π': r'\Pi', 'Σ': r'\Sigma',
    'Υ': r'\Upsilon', 'Φ': r'\Phi', 'Ψ': r'\Psi', 'Ω': r'\Omega', 'ℓ': r'\ell',
    'ℕ': r'\mathbb{N}', '𝔹': r'\mathbb{B}', 'ℤ': r'\mathbb{Z}', 'ℚ': r'\mathbb{Q}',
    'ℝ': r'\mathbb{R}', 'ℂ': r'\mathbb{C}', '𝕃': r'\mathbb{L}', '𝕊': r'\mathbb{S}',
    '𝕋': r'\mathbb{T}', '𝔸': r'\mathbb{A}', 'ℙ': r'\mathbb{P}', 'ℍ': r'\mathbb{H}',
    '⊕': r'\oplus', '⊗': r'\otimes', '⊙': r'\odot', '⊖': r'\ominus',
    '◁': r'\triangleleft', '▷': r'\triangleright', '▸': r'\triangleright',
    '→': r'\to', '←': r'\leftarrow', '↔': r'\leftrightarrow', '↦': r'\mapsto',
    '⇒': r'\Rightarrow', '⇐': r'\Leftarrow', '⇔': r'\Leftrightarrow', '⇓': r'\Downarrow',
    '⇑': r'\Uparrow', '≡': r'\equiv', '≢': r'\not\equiv', '≠': r'\neq',
    '≤': r'\le', '≥': r'\ge', '×': r'\times', '÷': r'\div', '−': '-',
    '∗': '*', '⋆': r'\star', '·': r'\cdot', '∘': r'\circ', '⋅': r'\cdot',
    '∀': r'\forall', '∃': r'\exists', '∧': r'\land', '∨': r'\lor', '¬': r'\neg',
    '∈': r'\in', '∉': r'\notin', '⊆': r'\subseteq', '⊂': r'\subset', '∪': r'\cup',
    '∩': r'\cap', '∅': r'\emptyset', '∞': r'\infty', '∎': r'\square',
    '∑': r'\sum', '∏': r'\prod', '⊥': r'\bot', '⊤': r'\top', '⊢': r'\vdash',
    '⊨': r'\models', '⌊': r'\lfloor', '⌋': r'\rfloor', '⌈': r'\lceil', '⌉': r'\rceil',
    '…': r'\dots', '．': '.',
}


def norm_ws(s):
    s = re.sub(r'[\x00-\x08\x0b-\x1f\x7f]+', ' ', s)
    return re.sub(r'\s+', ' ', s).strip()


def norm_nospace(s):
    return re.sub(r'\s+', '', s)


def latex_text_escape(s):
    rep = {'\\': r'\textbackslash{}', '&': r'\&', '%': r'\%', '$': r'\$', '#': r'\#', '_': r'\_', '{': r'\{', '}': r'\}', '~': r'\textasciitilde{}', '^': r'\textasciicircum{}'}
    return ''.join(rep.get(c, c) for c in s)


def find_date_cn(text):
    m = re.search(r'(January|February|March|April|May|June|July|August|September|October|November|December)\s+(\d{1,2}),\s*(\d{4})', text)
    if m:
        return f'{int(m.group(3))}年{MONTHS[m.group(1)]}月{int(m.group(2))}日'
    m = re.search(r'(\d{4})\s*年\s*(\d{1,2})\s*月\s*(\d{1,2})\s*日', text)
    if m:
        return f'{m.group(1)}年{int(m.group(2))}月{int(m.group(3))}日'
    return ''


def span_text_join(spans):
    spans = sorted(spans, key=lambda s: (s['bbox'][0], s['bbox'][1]))
    out = ''
    prev = None
    for s in spans:
        t = re.sub(r'[\x00-\x08\x0b-\x1f\x7f]+', ' ', s['text'])
        if not t:
            continue
        if prev is not None:
            gap = s['bbox'][0] - prev['bbox'][2]
            if gap > 1.5 and out and not out.endswith(' ') and not t.startswith(' ') and (out[-1].isalnum() and t[0].isalnum()):
                out += ' '
        out += t
        prev = s
    return out


def raw_lines(page):
    out = []
    for bi, b in enumerate(page.get_text('dict')['blocks']):
        if b['type'] != 0:
            continue
        for li, l in enumerate(b['lines']):
            spans = [s for s in l['spans'] if s['text']]
            if not spans:
                continue
            x0 = min(s['bbox'][0] for s in spans)
            y0 = min(s['bbox'][1] for s in spans)
            x1 = max(s['bbox'][2] for s in spans)
            y1 = max(s['bbox'][3] for s in spans)
            out.append({'spans': sorted(spans, key=lambda s: s['bbox'][0]), 'bbox': [x0, y0, x1, y1], 'block': bi, 'line': li})
    return out


def visual_rows(lines, y_tol=2.6, max_hgap=30.0):
    rows = []
    for ln in sorted(lines, key=lambda r: (r['bbox'][1], r['bbox'][0])):
        x0, y0, x1, y1 = ln['bbox']
        yc = (y0 + y1) / 2
        placed = False
        for row in reversed(rows[-8:]):
            rx0, ry0, rx1, ry1 = row['bbox']
            ryc = (ry0 + ry1) / 2
            sz_a = max(s['size'] for s in ln['spans'])
            sz_b = max(s['size'] for s in row['spans'])
            hgap = max(x0, rx0) - min(x1, rx1)
            if abs(yc - ryc) <= y_tol and abs(sz_a - sz_b) < 5.0 and hgap <= max_hgap:
                row['spans'].extend(ln['spans'])
                row['spans'].sort(key=lambda s: s['bbox'][0])
                row['bbox'] = [min(rx0, x0), min(ry0, y0), max(rx1, x1), max(ry1, y1)]
                placed = True
                break
        if not placed:
            rows.append({'spans': list(ln['spans']), 'bbox': [x0, y0, x1, y1]})
    for r in rows:
        r['text'] = span_text_join(r['spans']).strip()
    rows.sort(key=lambda r: (round(r['bbox'][1], 1), r['bbox'][0]))
    return [r for r in rows if r['text']]


def beamer_span_kind(s):
    f = s['font']
    if f.startswith('CMSS') and not f.startswith('CMSSI'):
        return 'text'
    return 'math'


def ppt_span_kind(s):
    f = s['font']
    if f.startswith('Menlo') or f.startswith('CambriaMath') or f.startswith('Consolas'):
        return 'math'
    return 'text'


def prose_stats(spans, text):
    letters_cmss = sum(len(re.findall(r'[A-Za-z]', s['text'])) for s in spans if beamer_span_kind(s) == 'text')
    letters_math = sum(len(re.findall(r'[A-Za-z]', s['text'])) for s in spans if beamer_span_kind(s) == 'math')
    words = re.findall(r"[A-Za-z][A-Za-z'-]*", text)
    stop = sum(1 for w in words if w.lower() in STOP)
    cjk = sum(1 for c in text if '\u4e00' <= c <= '\u9fff')
    eqs = text.count('=')
    return letters_cmss, letters_math, words, stop, cjk, eqs


EXTRA_PROSE_WORDS = set('holds exist such from following homomorphism homomorphisms operator operators associative commutative idempotent singleton concatenation bag set view either reduction range finite accept problem proof sketch simple straightforward induction left right respectively equivalent identity unit zero given suppose assume let denote denoted implies thus hence therefore so get we have has if iff for all any each two three four one non-empty while involving requires computation computations rhs lhs represents represent thus therefore moreover fusing precisely combine combining'.split())


def is_prose_beamer(row):
    text = row['text']
    spans = row['spans']
    stripped = text.strip()
    lc, lm, words, stop, cjk, eqs = prose_stats(spans, text)
    has_math_font_sym = any(s['font'].startswith(('CMSY', 'MSBM', 'CMMI')) and s['text'].strip() for s in spans)
    if re.match(r'^Proof\.?\s+Let\b', stripped, re.I):
        return True
    stop_no_a = sum(1 for w in words if w.lower() in STOP and w.lower() != 'a')
    if not has_math_font_sym and eqs == 0 and (stop_no_a >= 1 or cjk >= 1):
        if not (re.fullmatch(r'[A-Za-z][A-Za-z0-9_+]*', stripped) and row['bbox'][0] > 60 and stripped.lower() not in EN_PROSE_WORDS):
            return True
    low_words = [w.lower() for w in words]
    sw = stop + sum(1 for w in low_words if w in EXTRA_PROSE_WORDS and w not in STOP)
    if stripped.startswith('=') or stripped.startswith('{'):
        return False
    if re.search(r'\{\s*(def\.|definition|by\b|lemma|rule|induction|hyp)', stripped, re.I):
        return False
    if stripped.lower() == 'where' or (re.match(r'^where\b', stripped, re.I) and ('=' in stripped or '≡' in stripped)):
        return False
    if eqs == 0 and row['bbox'][0] < 50 and re.match(r'^[a-z][a-z-]*\s+[a-z]+(\):|\)|,|:)?$', stripped):
        return True
        return False
    if ' then ' in (' ' + stripped.lower() + ' ') and ' else ' in (' ' + stripped.lower() + ' '):
        return False
    if any(sym in stripped for sym in '≥≤≡≠') and eqs >= 1 and len(words) < 12:
        return False
    if cjk >= 3 and len(words) * 3 < cjk * 2:
        return True
    if re.match(r'^(Proof Sketch|Proof|Exercise|Examples?|Definitions?|Theorems?|Lemmas?|Solution|Idea|Notes?|Remarks?|Questions?|Homework|Answers?|Outline|Reasoning|Claim|Property)\b', text):
        if eqs == 0 and len(words) <= 8:
            return True
    if sw >= 3 and eqs == 0:
        return True
    if sw >= 2 and eqs <= 1 and len(words) >= 6 and re.search(r'\s', stripped):
        # avoid algebraic rows like "case ... of ..."
        if not re.match(r'^(case\b|data\b|module\b)', stripped, re.I):
            return True
    if len(words) <= 3 and any(w in ('simple', 'trivial', 'induction', 'straightforward') for w in low_words) and eqs == 0:
        return True
    if eqs == 0 and lm == 0 and lc >= 2:
        if re.fullmatch(r'[A-Za-z][A-Za-z0-9_+]*', text) and row['bbox'][0] > 60 and len(text) > 3 and text.lower() not in EN_PROSE_WORDS:
            return False
        return True
    if eqs <= 1 and stop >= 1 and lc >= lm * 0.7 and lc >= 8:
        return True
    return False


def is_prose_ppt(row):
    text = row['text']
    spans = row['spans']
    total_chars = sum(len(s['text'].strip()) for s in spans if s['text'].strip())
    menlo_chars = sum(len(s['text'].strip()) for s in spans if s['font'].startswith('Menlo'))
    cambria_chars = sum(len(s['text'].strip()) for s in spans if s['font'].startswith('CambriaMath'))
    cjk = sum(1 for c in text if '\u4e00' <= c <= '\u9fff')
    words = re.findall(r"[A-Za-z][A-Za-z'-]*", text)
    stop = sum(1 for w in words if w.lower() in STOP or w.lower() in EN_PROSE_WORDS)
    if menlo_chars > total_chars * 0.45:
        return False
    if ('[]' in text or '::' in text or ':=' in text) and len(words) <= 4 and stop <= 1 and cjk < 2:
        return False
    if cjk >= 4 and menlo_chars + cambria_chars < total_chars * 0.5:
        return True
    if re.match(r'^(Ctrl|Alt|Shift)', text) and len(text) < 35:
        return False
    if eqs := (text.count('≡') + text.count('=')):
        if eqs >= 2 and stop < 3:
            return False
    if stop >= 2 and menlo_chars + cambria_chars < total_chars * 0.5:
        return True
    if cambria_chars < 3 and menlo_chars == 0 and total_chars >= 2 and (cjk >= 2 or words):
        return True
    if cjk >= 2 and menlo_chars == 0 and text.count('=') <= 1 and stop >= 1:
        return True
    return False


def ch_is_combining(ch):
    return ch == '̸' or ch == '⃣'


def build_math_token(span_group, kind_func):
    spans = [s for s in span_group if s['text']]
    if not spans:
        return {'md': '', 'tex': '', 'plain': ''}
    base_size = max(s['size'] for s in spans)
    y0 = min(s['bbox'][1] for s in spans)
    y1 = max(s['bbox'][3] for s in spans)
    raw_join = ''.join(s['text'] for s in spans).strip()
    if kind_func == ppt_span_kind and spans[0]['font'].startswith('Menlo') and all(ord(c) < 128 for c in raw_join):
        code = norm_ws(raw_join)
        md = '`' + code.replace('`', "'") + '`'
        tex = r'\texttt{' + latex_text_escape(code) + '}'
        return {'md': md, 'tex': tex, 'plain': code}

    extra_map = {'◦': r'\circ', '△': r'\triangle', '↑': r'\uparrow', '↓': r'\downarrow', '′': "'"}
    token_groups = []
    for s in spans:
        t = s['text']
        if not t.strip():
            continue
        sz = s['size']
        sy0, sy1 = s['bbox'][1], s['bbox'][3]
        toks = []
        for m in re.finditer(r'[A-Za-z]{2,}|[A-Za-z]|[^A-Za-z]', t):
            seg = m.group(0)
            if ord(seg[0]) < 32 or ch_is_combining(seg):
                continue
            if re.fullmatch(r'[A-Za-z]{2,}', seg):
                toks.append(r'\mathit{' + seg + '}')
            elif re.fullmatch(r'[A-Za-z]', seg):
                toks.append(seg)
            else:
                ch = seg
                if ch.isspace():
                    continue
                mapped = extra_map.get(ch, SYM_MAP.get(ch))
                if mapped:
                    toks.append(mapped)
                elif ch == '_':
                    toks.append(r'\_')
                elif ch == '^':
                    toks.append("'")
                elif ch in '$%#&':
                    toks.append({'$': r'\$', '%': r'\%', '#': r'\#', '&': r'\&'}[ch])
                elif ch in '{}':
                    continue
                else:
                    toks.append(ch)
        if toks and sz < base_size * 0.82:
            is_sub = (sy0 > y0 + 1.2) and (sy1 >= y1 - 3.0)
            is_sup = (sy1 < y1 - 0.8 and sy0 < y0 + 2.2) or sy1 < y1 - 2.0
            if is_sub:
                toks = ['_{' + ' '.join(toks) + '}']
            elif is_sup:
                toks = ['^{' + ' '.join(toks) + '}']
        token_groups.extend(toks)
    if not token_groups:
        return {'md': '', 'tex': '', 'plain': norm_ws(raw_join)}
    joined = r'\,'.join(token_groups)
    while re.search(r'_\{([^{}]*)\}\s*_\{([^{}]*)\}', joined):
        joined = re.sub(r'_\{([^{}]*)\}\s*_\{([^{}]*)\}', lambda m: '_{' + m.group(1) + m.group(2) + '}', joined)
    while re.search(r'\^\{([^{}]*)\}\s*\^\{([^{}]*)\}', joined):
        joined = re.sub(r'\^\{([^{}]*)\}\s*\^\{([^{}]*)\}', lambda m: '^{' + m.group(1) + m.group(2) + '}', joined)
    # remove duplicate empty groups / tidy braces spacing
    joined = re.sub(r'\s+', ' ', joined).strip()
    # add space between closing brace command and following backslash already space-joined
    plain_join = norm_ws(' '.join(''.join(x['text'] for x in []) if False else '') ) if False else None
    plain_raw = span_text_join(spans)
    comp = mathfmt.compact_arrows(joined)
    return {'md': '$' + comp + '$', 'tex': '$' + comp + '$', 'plain': plain_raw}


def build_prose_item(rows, page_w, kind_func):
    text_parts = []
    line_raw_list = []
    line_plain_list = []
    repls = {}
    k = 0
    if kind_func == beamer_span_kind:
        all_sp = [sp for r in rows for sp in r['spans']]
        raw_rows = mathfmt.visual_rows_from_spans(all_sp, y_tol=5.0)
        row_span_lists = []
        for sp_list in raw_rows:
            new_list = []
            for j, ss in enumerate(sp_list):
                if '̸' in ss['text']:
                    # find '=' in same row within 20pt after slash bbox
                    for k2, other in enumerate(sp_list):
                        if other['text'].strip() == '=' and 0 <= other['bbox'][0] - ss['bbox'][0] < 22:
                            sp_list[k2] = dict(other, text='≠', font='CMSY10')
                            break
                    new_t = ss['text'].replace('̸', '')
                    if new_t.strip():
                        new_list.append(dict(ss, text=new_t))
                else:
                    new_list.append(ss)
            row_span_lists.append(new_list)
    for ri, row_sp in enumerate(row_span_lists if kind_func == beamer_span_kind else [r['spans'] for r in rows]):
        spans = sorted(row_sp, key=lambda s: s['bbox'][0])
        if kind_func == beamer_span_kind:
            # filter empty text spans and resolve ̸ across same baseline span list cleanly
            spans = [sp for sp in spans if sp['text']]

        mflags = []
        for s in spans:
            if kind_func == beamer_span_kind:
                mflags.append(s['font'].startswith(('CMSY', 'CMMI', 'MSBM')) and bool(s['text'].strip()))
            else:
                mflags.append(kind_func(s) == 'math')

        def hgap(a, b):
            ax0, ax1 = a['bbox'][0], a['bbox'][2]
            bx0, bx1 = b['bbox'][0], b['bbox'][2]
            return max(0.0, max(ax0, bx0) - min(ax1, bx1))

        if kind_func == beamer_span_kind:
            nonspace = [i for i, s in enumerate(spans) if s['text'].strip()]
            # link pure punctuation CMSS tokens adjacent to math tokens (brackets, =, :, etc.)
            for _ in range(3):
                for i in nonspace:
                    if mflags[i]:
                        continue
                    t_strip = spans[i]['text'].strip()
                    if re.fullmatch(r'[()\[\]{}=:+,.;/<>*-]+', t_strip):
                        for pos_i, ii in enumerate(nonspace):
                            if ii == i or not mflags[ii]:
                                continue
                            if hgap(spans[i], spans[ii]) < 3.5:
                                mflags[i] = True
                                break
                # link single-letter CMSSI variables to math within 9pt gap
                for i in nonspace:
                    if mflags[i]:
                        continue
                    t_strip = spans[i]['text'].strip()
                    if len(t_strip) == 1 and t_strip.lower() != 'a' and t_strip.isalpha() and spans[i]['font'].startswith('CMSSI'):
                        for ii in nonspace:
                            if ii != i and mflags[ii] and hgap(spans[i], spans[ii]) < 9.0:
                                mflags[i] = True
                                break
        seg = []
        cur_math = []
        last_x1 = [None]
        def flush_math():
            nonlocal cur_math, k
            if not cur_math:
                return
            if kind_func == beamer_span_kind:
                tmath = mathfmt.compact_arrows(mathfmt.spans_to_math(cur_math))
                tok = {'md': '$' + tmath + '$', 'tex': '$' + tmath + '$', 'plain': span_text_join(cur_math)} if tmath.strip() else {'tex': '', 'md': ''}
            else:
                tok = build_math_token(cur_math, kind_func)
            if tok.get('tex'):
                key = f'm{k}'
                repls[key] = tok
                if last_x1[0] is not None and cur_math[0]['bbox'][0] - last_x1[0] > 1.2 and seg and not seg[-1].endswith(' '):
                    seg.append(' ')
                seg.append(f'<{key}/>')
                last_x1[0] = max(x['bbox'][2] for x in cur_math)
                k += 1
            cur_math = []
        for si, s in enumerate(spans):
            kk = 'math' if mflags[si] else 'text'
            if kind_func != beamer_span_kind:
                kk = kind_func(s)
            t = s['text']
            if not t:
                continue
            if not t.strip():
                if cur_math:
                    cur_math.append(s)
                elif kk == 'math':
                    cur_math.append(s)
                else:
                    seg.append(t)
                continue
            if kk == 'math':
                cur_math.append(s)
            else:
                flush_math()
                sx0 = s['bbox'][0]
                if last_x1[0] is not None and sx0 - last_x1[0] > 1.2 and seg and not seg[-1].endswith(' '):
                    seg.append(' ')
                seg.append(t)
                last_x1[0] = s['bbox'][2]
        flush_math()
        line_s = norm_ws(''.join(seg))
        line_s = re.sub(r'\s+([,:;?])', r'\1', line_s)
        line_s = re.sub(r'(?<=[A-Za-z0-9])<m', ' <m', line_s)
        line_s = re.sub(r'(<m\d+/>)(?=[A-Za-z])', r'\1 ', line_s)
        if line_s:
            line_raw_list.append(line_s)
        plain_s = span_text_join(spans).strip()
        if plain_s:
            line_plain_list.append(plain_s)
    if kind_func == beamer_span_kind:
        all_sp_plain = [sp for r in rows for sp in r['spans']]
        prs = mathfmt.visual_rows_from_spans(all_sp_plain, y_tol=5.2)
        line_plain_list = [re.sub(r'\s+', ' ', span_text_join(ss)).strip() for ss in prs if ss]
    raw_text = norm_ws(' '.join(line_raw_list))
    return {
        'kind': 'prose',
        'raw': raw_text,
        'lines_raw': line_raw_list,
        'lines_plain': line_plain_list,
        'repls': repls,
        'bbox': [min(r['bbox'][0] for r in rows), min(r['bbox'][1] for r in rows), max(r['bbox'][2] for r in rows), max(r['bbox'][3] for r in rows)],
    }


def dedup_prose_in_items(items):
    # within accumulated lists dedupe identical prose raw strings (except very short labels like "Idea:"? Keep one)
    out = []
    seen_prose = {}
    for it in items:
        if it['kind'] == 'prose':
            key = norm_nospace(it['raw'])
            if key in seen_prose:
                continue
            seen_prose[key] = True
        out.append(it)
    return out


def crop_png(page, rect, path, dpi=220):
    rect = pymupdf.Rect(rect) & page.rect
    pix = page.get_pixmap(clip=rect, dpi=dpi, alpha=False)
    pix.save(str(path))
    return {'path': None, 'width_pt': rect.width, 'bbox': list(rect), 'page': page.number + 1}


def beamer_card_rects(page):
    cards = []
    drs = page.get_drawings()
    for d in drs:
        r = pymupdf.Rect(d['rect'])
        fill = d.get('fill')
        if not fill or r.width < 250 or r.width > 330:
            continue
        if r.y0 < 28 or r.y0 > 250 or not (9 <= r.height <= 22):
            continue
        # saturated dark header bar (red/green/blue) or light? header bars saturated: max-min > 0.2
        if max(fill) - min(fill) < 0.18 and sum(fill) < 2.0:
            continue
        # find body light fill rect starting near r.y1 - 2
        body_bottom = r.y1 + 2
        for bd in drs:
            br = pymupdf.Rect(bd['rect'])
            bf = bd.get('fill')
            if not bf or br.width < 250 or br.height < 5:
                continue
            if abs(br.x0 - r.x0) < 3 and abs(br.y0 - (r.y1 - 2)) < 10 and sum(bf) > 2.3:
                body_bottom = max(body_bottom, br.y1)
        cards.append({'rect': [r.x0, r.y0, r.x1, body_bottom], 'fill': fill, 'hdr_y1': r.y1})
    # dedupe same y0
    uniq = []
    for c in sorted(cards, key=lambda c: (c['rect'][1], -c['rect'][3])):
        if not uniq or abs(c['rect'][1] - uniq[-1]['rect'][1]) > 4:
            uniq.append(c)
    return uniq


def is_pseudo_code_rows(grp):
    t = ' '.join(r['text'] for r in grp)
    return (';' in t and ('for' in t or 'return' in t or ':=' in t)) or ('for' in t and '{' in t and '}' in t)


def is_special_beamer_math_group(page, grp):
    y0 = min(r['bbox'][1] for r in grp)
    y1 = max(r['bbox'][3] for r in grp)
    x0 = min(r['bbox'][0] for r in grp)
    x1 = max(r['bbox'][2] for r in grp)
    bars = 0
    vecs = 0
    for d in page.get_drawings():
        rr = pymupdf.Rect(d['rect'])
        if rr.width > 150 and rr.height > 12:
            continue
        fill = d.get('fill')
        if fill and sum(fill) < 0.5 and rr.width > 40 and rr.height > 8:
            continue
        if rr.height < 2.0 and 8 < rr.width < 150:
            cy = (rr.y0 + rr.y1) / 2
            if y0 + 2.5 < cy < y1 - 2.5 and min(x1, rr.x1) - max(x0, rr.x0) > 0:
                bars += 1
        elif rr.width >= 4 or rr.height >= 4:
            cx = (rr.x0 + rr.x1) / 2
            cy = (rr.y0 + rr.y1) / 2
            if x0 - 8 < cx < x1 + 12 and y0 - 8 < cy < y1 + 10 and rr.width < 130 and rr.height < 90:
                vecs += 1
    return bars > 0 or vecs > 6


def math_crop_item(page, group_rows, top_bound, bot_bound, prefix):
    x0 = max(18.0, min(r['bbox'][0] for r in group_rows) - 6.0)
    x1 = min(page.rect.width - 20.0, max(r['bbox'][2] for r in group_rows) + 8.0)
    y0 = max(top_bound, min(r['bbox'][1] for r in group_rows) - 3.0)
    y1 = min(bot_bound, max(r['bbox'][3] for r in group_rows) + 3.5)
    if y1 <= y0 + 2:
        y0, y1 = min(r['bbox'][1] for r in group_rows) - 2, max(r['bbox'][3] for r in group_rows) + 3
    for d in page.get_drawings():
        rr = pymupdf.Rect(d['rect'])
        if rr.height < 2.0 and 12 < rr.width < 150 and rr.y0 > 35 and rr.y1 < 251:
            rcy = (rr.y0 + rr.y1) / 2
            if y0 <= rcy <= y1 and min(x1, rr.x1) - max(x0, rr.x0) > 0:
                x0 = min(x0, rr.x0 - 2)
                x1 = max(x1, rr.x1 + 2)
    rel = f'{prefix}_c{next(CROP_SEQ):06d}.png'
    path = ASSETS / rel
    info = crop_png(page, (x0, y0, x1, y1), path)
    info['path'] = 'assets/' + rel
    info['kind'] = 'crop'
    info['text'] = norm_ws(' '.join(r['text'] for r in group_rows))
    info['bbox'] = [x0, y0, x1, y1]
    return info


def build_beamer_page_items(page, excluded_header_lines, prefix):
    rows = visual_rows(raw_lines(page))
    cards = beamer_card_rects(page)
    card_headers = []
    body_rows = []
    y_min_body = 0
    frame_title_parts = []
    ft_bottom = 0.0
    for r in rows:
        x0, y0, x1, y1 = r['bbox']
        maxsz = max(s['size'] for s in r['spans'])
        tchars = sum(len(sp['text'].strip()) for sp in r['spans'] if sp['text'].strip())
        wchars = sum(len(sp['text'].strip()) for sp in r['spans'] if sp['text'].strip() and sp['color'] == 0xFFFFFF)
        wratio = wchars / max(1, tchars)
        col = 0xFFFFFF if wratio > 0.8 else 0
        if wratio > 0.8 and maxsz > 12.5 and y0 < 40 and x0 < 45:
            frame_title_parts.append(r['text'])
            ft_bottom = max(ft_bottom, y1)
            continue
        if maxsz < 8.0 and (y0 < 40 or y0 > 250):
            continue
        if y1 <= 19.5 and y0 < 18:
            continue
        if y0 >= 253:
            continue
        # card header only if inside real colored header bar rect and mostly white
        assigned_hdr = False
        for ci, c in enumerate(cards):
            if c['rect'][1] - 2 <= (y0 + y1) / 2 <= c['hdr_y1'] + 1.5 and wratio > 0.8 and maxsz < 12.5:
                r['is_card_hdr'] = True
                r['card_idx'] = ci
                body_rows.append(r)
                assigned_hdr = True
                break
        if assigned_hdr:
            continue
        if y0 < max(20.0, ft_bottom + 1.5 if frame_title_parts else 22.0) and wratio < 0.8:
            continue
        body_rows.append(r)

    frame_title = norm_ws(' '.join(frame_title_parts))

    # Assign rows to cards by y center inside card rect; card header rows start cards
    body_rows.sort(key=lambda r: (r['bbox'][1], r['bbox'][0]))
    assigned = set()
    card_objs = []
    sorted_cards = sorted(cards, key=lambda c: c['rect'][1])
    for ci, c in enumerate(cards):
        cr = c['rect']
        hdr_rows = [r for r in body_rows if r.get('is_card_hdr') and r.get('card_idx') == ci]
        next_cy0 = min((oc['rect'][1] - 2 for oi, oc in enumerate(cards) if oc['rect'][1] > c['rect'][1] + 5), default=254.0)
        bot_lim = min(cr[3] + 14.0, next_cy0)
        inner = [r for r in body_rows if not r.get('is_card_hdr') and cr[0] - 8 <= (r['bbox'][0] + r['bbox'][2]) / 2 <= cr[2] + 8 and (r['bbox'][1] + r['bbox'][3]) / 2 > c['hdr_y1'] and (r['bbox'][1] + r['bbox'][3]) / 2 < bot_lim]
        for r in hdr_rows + inner:
            assigned.add(id(r))
        fill = c['fill']
        color = 'green' if fill[1] > fill[0] + 0.05 else ('blue' if fill[2] > fill[0] + 0.05 else 'red')
        card_objs.append({'y0': cr[1], 'y1': cr[3], 'hdr_rows': hdr_rows, 'rows': inner, 'color': color})

    outside_rows = [r for r in body_rows if id(r) not in assigned]

    def classify_cluster(grp):
        joined = norm_ws(' '.join(r['text'] for r in grp))
        st = joined.strip()
        if st.lower() == 'where':
            return True
        no_brace = re.sub(r'\{[^{}]*\}', ' ', joined)
        words = re.findall(r"[A-Za-z][A-Za-z'-]*", no_brace)
        loww = [w.lower() for w in words]
        stop_nb = sum(1 for w in loww if w in STOP and w != 'a')
        sw_nb = stop_nb + sum(1 for w in loww if w in EXTRA_PROSE_WORDS and w not in STOP)
        cjk = sum(1 for c in joined if '\u4e00' <= c <= '\u9fff')
        eqs = joined.count('=')
        sym_chars = sum(len(s['text'].strip()) for r in grp for s in r['spans'] if s['font'].startswith(('CMSY', 'CMMI', 'MSBM')))
        if cjk >= 3 and len(words) * 2 < cjk * 3:
            return True
        if re.match(r'^(Proof Sketch|Proof|Exercise|Examples?|Definitions?|Theorems?|Lemmas?|Solution|Idea|Notes?|Remarks?|Questions?|Homework|Answers?|Outline|Reasoning|Claim|Property)\b', st) and eqs == 0 and len(words) <= 10:
            return True
        if (st.startswith('=') or st.startswith('{')) and sw_nb < 4:
            return False
        if re.match(r'^where\b', st, re.I) and (eqs >= 1 or '≡' in st) and sw_nb < 4:
            return False
        low_join = ' ' + st.lower() + ' '
        if ' then ' in low_join and ' else ' in low_join and eqs >= 1 and sw_nb < 4:
            return False
        if any(sym in st for sym in '≥≤≡≠') and eqs >= 1 and sw_nb < 3:
            return False
        if sw_nb >= 3 and eqs == 0:
            return True
        if eqs == 0 and sw_nb >= 1 and len(words) <= 4 and sym_chars == 0:
            return True
        if sw_nb >= 4 and eqs <= 2 and len(words) >= 8 and sym_chars < max(8, len(joined) * 0.3):
            return True
        if eqs == 0 and sym_chars <= 2 and sw_nb >= 1 and len(words) >= 2:
            return True
        if len(grp) == 1:
            return is_prose_beamer(grp[0])
        return False

    def can_merge_rows(prev_r, next_r):
        ps, ns = prev_r['text'].strip().lower(), next_r['text'].strip().lower()
        if ps == 'where' or ns == 'where':
            return False
        gap = next_r['bbox'][1] - prev_r['bbox'][3]
        pitch = next_r['bbox'][1] - prev_r['bbox'][1]
        szp = max(s['size'] for s in prev_r['spans'])
        szn = max(s['size'] for s in next_r['spans'])
        if abs(szp - szn) > 3.5 and abs(szp - szn) > 0.35 * max(szp, szn):
            return False
        if gap < -2 or pitch < 4.5:
            return True
        if pitch < 15.8 and gap < 5.2:
            return True
        prev_end = prev_r['text'].rstrip()
        next_start = next_r['text'].lstrip()
        cont_like = bool(prev_end and prev_end[-1] not in '.!?。！？') and bool(next_start and next_start[0].isascii() and next_start[0].isalpha() and next_start[0].islower())
        if cont_like and pitch < 17.0 and gap < 8.0:
            return True
        return False

    def rows_to_items(rws):
        if not rws:
            return []
        rws = sorted(rws, key=lambda r: (r['bbox'][1], r['bbox'][0]))
        groups = []
        cur = [rws[0]]
        for r in rws[1:]:
            if can_merge_rows(cur[-1], r):
                cur.append(r)
            else:
                groups.append(cur)
                cur = [r]
        if cur:
            groups.append(cur)

        items = []
        for gi, grp in enumerate(groups):
            is_prose_cl = classify_cluster(grp)
            raw_text = norm_ws(' '.join(r['text'] for r in grp))
            gb = [min(r['bbox'][0] for r in grp), min(r['bbox'][1] for r in grp), max(r['bbox'][2] for r in grp), max(r['bbox'][3] for r in grp)]
            if is_prose_cl:
                pit = build_prose_item(grp, page.rect.width, beamer_span_kind)
                pit['y'] = pit['bbox'][1]
                pit['_src_page'] = page.number + 1
                items.append(pit)
            else:
                if is_pseudo_code_rows(grp):
                    code_lines = [span_text_join(r['spans']) for r in grp]
                    items.append({'kind': 'code', 'code': '\n'.join(code_lines), 'text': raw_text, 'bbox': gb, 'page': page.number + 1, 'y': gb[1], '_src_page': page.number + 1})
                elif is_special_beamer_math_group(page, grp):
                    all_other = [r for r in body_rows if not (r['bbox'][1] < grp[-1]['bbox'][3] and r['bbox'][3] > grp[0]['bbox'][1])]
                    above = [r['bbox'][3] for r in all_other if r['bbox'][3] <= grp[0]['bbox'][1] + 3]
                    below = [r['bbox'][1] for r in all_other if r['bbox'][1] >= grp[-1]['bbox'][3] - 3]
                    top_b = max(above) + 0.5 if above else 25.0
                    bot_b = min(below) - 0.5 if below else 252.0
                    x0 = max(22.0, gb[0] - 6.0)
                    x1 = min(page.rect.width - 22.0, gb[2] + 8.0)
                    y0 = max(top_b, gb[1] - 3.0)
                    y1 = min(bot_b, gb[3] + 3.5)
                    for d in page.get_drawings():
                        rr = pymupdf.Rect(d['rect'])
                        if rr.width > 150 and rr.height > 12 or (rr.y1 < 35 or rr.y0 > 251):
                            continue
                        cx, cy = (rr.x0 + rr.x1) / 2, (rr.y0 + rr.y1) / 2
                        if y0 - 12 < cy < y1 + 12 and x0 - 20 < cx < x1 + 20 and rr.width < 200 and rr.height < 150:
                            ny0, ny1 = min(y0, rr.y0 - 2), max(y1, rr.y1 + 2)
                            nx0, nx1 = min(x0, rr.x0 - 2), max(x1, rr.x1 + 2)
                            if ny0 >= top_b and ny1 <= bot_b:
                                x0, y0, x1, y1 = nx0, ny0, nx1, ny1
                    rel = f'{prefix}_fig_{next(CROP_SEQ):05d}.png'
                    info = crop_png(page, (x0, y0, x1, y1), ASSETS / rel)
                    info['path'] = 'assets/' + rel
                    info['kind'] = 'crop'
                    info['text'] = raw_text
                    info['y'] = y0
                    info['bbox'] = [x0, y0, x1, y1]
                    items.append(info)
                else:
                    all_sp = [sp for r in grp for sp in r['spans']]
                    mrows = mathfmt.visual_rows_from_spans(all_sp, y_tol=4.6)
                    tex = mathfmt.math_rows_to_latex(mrows)
                    if mrows and mrows[0]:
                        mgb = [min(sp['bbox'][0] for r in mrows for sp in r), min(sp['bbox'][1] for r in mrows for sp in r), max(sp['bbox'][2] for r in mrows for sp in r), max(sp['bbox'][3] for r in mrows for sp in r)]
                    else:
                        mgb = gb
                    mtxt = norm_ws(' '.join(''.join(sp['text'] for sp in r) for r in mrows))
                    items.append({'kind': 'math', 'tex': tex, 'text': mtxt, 'mrows_spans': mrows, 'bbox': mgb, 'page': page.number + 1, 'y': mgb[1], '_src_page': page.number + 1})
        # merge adjacent math items separated only by a small gap (within same list) so aligned equations stay one block
        merged_items = []
        for it in items:
            if merged_items and it['kind'] == 'math' and merged_items[-1]['kind'] == 'math' and '_src_page' in it:
                prev = merged_items[-1]
                gap = it['bbox'][1] - prev['bbox'][3]
                if gap < 5.5 and prev['_src_page'] == it['_src_page']:
                    comb_rows = prev.get('mrows_spans', []) + it.get('mrows_spans', [])
                    # only combine if comb_rows truly vertically ordered without overlap
                    prev['tex'] = mathfmt.math_rows_to_latex(comb_rows)
                    prev['text'] = norm_ws(prev['text'] + ' ' + it['text'])
                    prev['mrows_spans'] = comb_rows
                    prev['bbox'][2] = max(prev['bbox'][2], it['bbox'][2])
                    prev['bbox'][3] = max(prev['bbox'][3], it['bbox'][3])
                    continue
            merged_items.append(it)
        items = merged_items
        for it in items:
            it.pop('mrows_spans', None)
        items.sort(key=lambda it: it.get('y', it.get('bbox', [0, 0])[1]))
        return items

    result = []
    for co in card_objs:
        hdr_text_rows = co['hdr_rows']
        if hdr_text_rows:
            hdr_prose = build_prose_item(hdr_text_rows, page.rect.width, beamer_span_kind)
            hdr_raw = hdr_prose['raw']
            hdr_repls = hdr_prose['repls']
        else:
            hdr_raw, hdr_repls = '', {}
        inner_items = rows_to_items(co['rows'])
        el = {'type': 'card', 'y': co['y0'], 'raw': hdr_raw, 'repls': hdr_repls, 'color': co['color'], 'items': inner_items}
        result.append(el)
    for it in rows_to_items(outside_rows):
        it2 = {'type': 'item', 'y': it['bbox'][1], 'item': it}
        result.append(it2)
    result.sort(key=lambda e: e['y'])
    return frame_title, result


def merge_frame_pages(page_items_list):
    merged = []

    def item_key(it):
        if it['kind'] == 'prose':
            return ('p', norm_nospace(it['raw']))
        if it['kind'] == 'math':
            return ('m', norm_nospace(it.get('text', '')))
        if it['kind'] == 'code':
            return ('code', norm_nospace(it.get('code', '')))
        return ('c', norm_nospace(it.get('text', '')), round(it.get('width_pt', 0)))

    for els in page_items_list:
        for el in els:
            if el['type'] == 'item':
                it = el['item']
                key = item_key(it)
                found = False
                for ex in merged:
                    if ex['type'] == 'item' and item_key(ex['item']) == key:
                        if key[0] != 'c' or len(key[1]) > 6:
                            found = True
                            break
                if not found:
                    merged.append(el)
            else:
                hkey = norm_nospace(el['raw'])
                found = None
                for ex in merged:
                    if ex['type'] == 'card' and (norm_nospace(ex['raw']) == hkey or (not hkey and abs(ex['y'] - el['y']) < 25)):
                        found = ex
                        break
                if found is None:
                    merged.append(el)
                else:
                    for sub in el['items']:
                        sk = item_key(sub)
                        dup = False
                        for ss in found['items']:
                            ss2 = item_key(ss) if 'kind' in ss else None
                            if ss2 is not None and sk[0] == ss2[0] and sk[1] == ss2[1]:
                                dup = True
                                break
                        if not dup:
                            found['items'].append(sub)

    def clean_list(lst):
        out = []
        for i, el in enumerate(lst):
            if el['type'] == 'item':
                it = el['item']
                if it['kind'] in ('math', 'code'):
                    tnorm = norm_nospace(it.get('text') or it.get('code', ''))
                    spage = it.get('_src_page', 0)
                    drop = False
                    for j, other in enumerate(lst):
                        if i != j and other['type'] == 'item' and other['item']['kind'] in ('math', 'code'):
                            oit = other['item']
                            if oit.get('_src_page', 0) > spage:
                                onorm = norm_nospace(oit.get('text') or oit.get('code', ''))
                                if 3 <= len(tnorm) and tnorm in onorm and len(onorm) > len(tnorm) + 4:
                                    drop = True
                                    break
                    if drop:
                        continue
            if el['type'] == 'card':
                its = el['items']
                kept = []
                for i, sub in enumerate(its):
                    if sub['kind'] in ('math', 'code'):
                        tnorm = norm_nospace(sub.get('text') or sub.get('code', ''))
                        spage = sub.get('_src_page', 0)
                        drop = False
                        for j, osub in enumerate(its):
                            if i != j and osub['kind'] in ('math', 'code') and osub.get('_src_page', 0) > spage:
                                onorm = norm_nospace(osub.get('text') or osub.get('code', ''))
                                if 3 <= len(tnorm) and tnorm in onorm and len(onorm) > len(tnorm) + 4:
                                    drop = True
                                    break
                        if drop:
                            continue
                    kept.append(sub)
                el = dict(el, items=kept)
            out.append(el)
        return out

    merged = clean_list(merged)
    merged.sort(key=lambda e: e.get('y', e.get('item', {}).get('y', 0)))
    return merged


def ppt_dark_boxes(page):
    rects = []
    for d in page.get_drawings():
        r = pymupdf.Rect(d['rect'])
        f = d.get('fill')
        if f and max(f) < 0.22 and r.width > 100 and r.height > 16 and r.y1 > 105:
            rects.append(r)
    merged = []
    for r in sorted(rects, key=lambda r: (r.y0, r.x0)):
        hit = None
        for m in merged:
            if not (r.y0 > m.y1 + 6 or r.y1 < m.y0 - 6 or r.x0 > m.x1 + 6 or r.x1 < m.x0 - 6):
                hit = m
                break
        if hit:
            hit |= r
        else:
            merged.append(pymupdf.Rect(r))
    return merged


def ppt_image_boxes(page, dark_boxes):
    raw = []
    for im in page.get_image_info():
        r = pymupdf.Rect(im['bbox'])
        # exclude bottom banner & logo & full bg
        if r.y0 >= 470 and r.width > 500:
            continue
        if r.x0 > 660 and r.y0 > 465 and r.width < 120:
            continue
        if r.width > page.rect.width * 0.92 and r.height > page.rect.height * 0.85:
            continue
        if r.width < 42 or r.height < 30:
            continue
        raw.append(r)
    # group overlapping / near-overlapping images (layered diagrams)
    groups = []
    for r in sorted(raw, key=lambda r: (r.y0, r.x0)):
        hit = None
        for g in groups:
            if not (r.y0 > g.y1 + 4 or r.y1 < g.y0 - 4 or r.x0 > g.x1 + 4 or r.x1 < g.x0 - 4):
                hit = g
                break
        if hit:
            hit |= r
        else:
            groups.append(pymupdf.Rect(r))
    # merge with dark boxes if overlapping
    out = []
    for g in groups:
        matched_dark = None
        for db in dark_boxes:
            inter = pymupdf.Rect(g) & db
            if not inter.is_empty and inter.width * inter.height > 0.25 * g.width * g.height:
                matched_dark = db
                break
        if matched_dark is not None:
            continue  # part of code box region
        out.append(g)
    return out


def ppt_slide_content(page):
    dark_boxes = ppt_dark_boxes(page)
    img_boxes = ppt_image_boxes(page, dark_boxes)
    # expand dark code boxes by small margin to include syntax colored border
    code_rects = [pymupdf.Rect(max(0, r.x0 - 3), max(0, r.y0 - 2), min(page.rect.width, r.x1 + 3), min(page.rect.height, r.y1 + 2)) for r in dark_boxes]
    fig_rects = [pymupdf.Rect(max(0, r.x0 - 4), max(0, r.y0 - 3), min(page.rect.width, r.x1 + 4), min(page.rect.height, r.y1 + 3)) for r in img_boxes]

    rows = visual_rows(raw_lines(page), y_tol=2.4, max_hgap=20.0)
    title_rows = []
    body = []
    for r in rows:
        x0, y0, x1, y1 = r['bbox']
        sz = max(s['size'] for s in r['spans'])
        fonts = [s['font'] for s in r['spans']]
        # page number at bottom left (Chalkboard or tiny digit)
        if y0 > 512 and x1 < 150 and len(r['text'].strip()) <= 4:
            continue
        # slide title: STKaiti 30+ at top
        if y0 < 118 and sz >= 25 and any(f.startswith('STKaiti') for f in fonts):
            title_rows.append(r)
            continue
        if y0 > 575:
            continue
        # lines inside bottom banner with nothing else? keep if real content above banner text
        body.append(r)
    title_rows.sort(key=lambda r: r['bbox'][1])
    slide_title = norm_ws(' '.join(r['text'] for r in title_rows))
    # clean missing spaces in title text from spans like List + in
    if 'Listsin Agda' in slide_title:
        slide_title = slide_title.replace('Listsin Agda', 'Lists in Agda')

    # elements on canvas: code boxes, figure boxes, prose/math clusters from rows outside pure figure interiors
    canvas = []  # list of dicts y, items, is_canvas_box
    for cr in code_rects:
        canvas.append({'y': cr.y0, 'rect': cr, 'kind': 'codebox'})
    for fr in fig_rects:
        canvas.append({'y': fr.y0, 'rect': fr, 'kind': 'fig'})

    outside = []
    inside_fig_prose = []  # (row, fig_rect)
    for r in body:
        x0, y0, x1, y1 = r['bbox']
        cy = (y0 + y1) / 2
        cx = (x0 + x1) / 2
        in_code = False
        for cr in code_rects:
            if cr.x0 - 2 <= cx <= cr.x1 + 2 and cr.y0 - 2 <= cy <= cr.y1 + 2:
                in_code = True
                break
            # also horizontal line inside vertical span overlapping code box x-range heavily
            inter_w = min(x1, cr.x1) - max(x0, cr.x0)
            if inter_w > 0.65 * (x1 - x0) and y0 >= cr.y0 - 1 and y1 <= cr.y1 + 1:
                in_code = True
                break
        if in_code:
            continue
        in_fig = None
        for fr in fig_rects:
            inter_w = min(x1, fr.x1) - max(x0, fr.x0)
            inter_h = min(y1, fr.y1) - max(y0, fr.y0)
            if inter_w > 0.5 * (x1 - x0) and inter_h > 0.5 * (y1 - y0):
                in_fig = fr
                break
        if in_fig is not None:
            if is_prose_ppt(r):
                inside_fig_prose.append((r, in_fig))
            continue
        # bottom banner area y>480 only skip non-content small bits? Keep real text (homework etc.)
        outside.append(r)

    # cluster outside rows into prose/math groups
    outside.sort(key=lambda r: (r['bbox'][1], r['bbox'][0]))
    flags = [is_prose_ppt(r) for r in outside]
    groups = []
    i = 0
    while i < len(outside):
        j = i
        while j + 1 < len(outside) and flags[j + 1] == flags[i]:
            gap = outside[j + 1]['bbox'][1] - outside[j]['bbox'][3]
            pitch = outside[j + 1]['bbox'][1] - outside[j]['bbox'][1]
            if flags[i]:
                if gap < 8.5 and pitch < 34:
                    j += 1
                    continue
            else:
                if gap < 9.0 and pitch < 32:
                    j += 1
                    continue
            break
        groups.append((i, j))
        i = j + 1

    for gi, (a, b) in enumerate(groups):
        grp = outside[a:b + 1]
        # check if cluster overlaps a canvas box rect (then skip or place carefully)
        gr_y0 = grp[0]['bbox'][1]
        gr_y1 = grp[-1]['bbox'][3]
        overlaps_canvas = False
        for cb in canvas:
            if 'rect' not in cb:
                continue
            cr = cb['rect']
            ox = min(max(r['bbox'][2] for r in grp), cr.x1) - max(min(r['bbox'][0] for r in grp), cr.x0)
            oy = min(gr_y1, cr.y1) - max(gr_y0, cr.y0)
            if ox > 0 and oy > 0.8 * (gr_y1 - gr_y0):
                overlaps_canvas = True
                break
        if overlaps_canvas:
            continue
        if flags[a]:
            pit = build_prose_item(grp, page.rect.width, ppt_span_kind)
            canvas.append({'y': pit['bbox'][1], 'kind': 'prose', 'item': pit})
        else:
            above = [r['bbox'][3] for r in outside[:a]] + [r['bbox'][3] for r in outside[b + 1:] if r['bbox'][3] <= grp[0]['bbox'][1]]
            below = [r['bbox'][1] for r in outside[b + 1:] if r['bbox'][1] >= grp[-1]['bbox'][3] - 1]
            top_b = max(above) + 1.0 if above else max(98.0, gr_y0 - 8.0)
            bot_b = min(below) - 1.0 if below else min(page.rect.height - 12, gr_y1 + 8.0)
            if bot_b < top_b:
                top_b, bot_b = gr_y0 - 3, gr_y1 + 3
            x0 = max(20.0, min(r['bbox'][0] for r in grp) - 6)
            x1 = min(page.rect.width - 20, max(r['bbox'][2] for r in grp) + 8)
            y0 = max(top_b, gr_y0 - 3)
            y1 = min(bot_b, gr_y1 + 4)
            rect_c = pymupdf.Rect(x0, y0, x1, y1)
            canvas.append({'y': y0, 'kind': 'coderegion', 'rect': rect_c})

    # attach inside-fig prose right after corresponding figure box
    fig_prose_map = {}
    for r, fr in inside_fig_prose:
        fig_prose_map.setdefault(round(fr.y0), []).append(r)

    canvas.sort(key=lambda e: e['y'])
    out_items = []
    for el in canvas:
        if el['kind'] in ('codebox', 'coderegion'):
            out_items.append(('CODE', el['y'], el['rect']))
        elif el['kind'] == 'fig':
            out_items.append(('FIG', el['y'], el['rect']))
        elif el['kind'] == 'prose':
            out_items.append(('ITEM', el['y'], el['item']))

    # attach inside-figure translated labels right after their figure
    fig_prose_map = {}
    for r, fr in inside_fig_prose:
        fig_prose_map.setdefault(round(fr.y0), []).append(r)

    final = []
    for entry in out_items:
        final.append(entry)
        if entry[0] == 'FIG':
            fy = round(entry[2].y0)
            for k in list(fig_prose_map.keys()):
                if abs((fy - 4) - k) < 10 or abs(fy - k) < 10:
                    rws_s = sorted(fig_prose_map[k], key=lambda r: (r['bbox'][1], r['bbox'][0]))
                    for rw in rws_s:
                        final.append(('ITEM', entry[1] + 0.1, build_prose_item([rw], page.rect.width, ppt_span_kind)))
                    del fig_prose_map[k]
    for k, rws in fig_prose_map.items():
        for rw in sorted(rws, key=lambda r: (r['bbox'][1], r['bbox'][0])):
            final.append(('ITEM', rw['bbox'][1], build_prose_item([rw], page.rect.width, ppt_span_kind)))

    final.sort(key=lambda e: e[1])
    items = []
    for entry in final:
        if entry[0] == 'ITEM':
            items.append(entry[2])
        elif entry[0] == 'CODE':
            items.append(('CODE', entry[2]))
        else:
            items.append(('FIG', entry[2]))
    return slide_title, items


def render_item_crops(items, page, ch_num, counter_start):
    out = []
    n = counter_start
    for it in items:
        if isinstance(it, tuple) and it[0] == 'CROP':
            rect, txt = it[1], it[2]
            rel = f'ch{ch_num:02d}_crop_{n:04d}.png'
            info = crop_png(page, rect, ASSETS / rel)
            info['path'] = 'assets/' + rel
            info['kind'] = 'crop'
            info['text'] = txt
            out.append(info)
            n += 1
        else:
            out.append(it)
    return out, n


def merge_raw_prose_pair(a, b):
    import copy
    out = copy.deepcopy(a)
    a_repls = dict(a.get('repls', {}))
    b_repls = dict(b.get('repls', {}))
    nums = [int(k[1:]) for k in a_repls.keys() if re.fullmatch(r'm[0-9]+', k)]
    nxt = max(nums, default=-1) + 1
    mapping = {}
    new_repls = dict(a_repls)
    for k, v in b_repls.items():
        nk = f'm{nxt}'
        nxt += 1
        mapping[k] = nk
        new_repls[nk] = v

    def subst_tags(text):
        def r(m):
            ok = m.group(0)[1:-2]
            nk = mapping.get(ok, ok)
            return '<' + nk + '/>'
        return TAG_RE.sub(r, text)

    new_raw = (a['raw'].rstrip() + ' ' + subst_tags(b['raw']).lstrip()).strip()
    new_raw = re.sub(r'\s+([,:;?])', r'\1', new_raw)
    out['raw'] = new_raw
    out['repls'] = new_repls
    out['lines_plain'] = (a.get('lines_plain') or []) + (b.get('lines_plain') or [])
    out['lines_raw'] = (a.get('lines_raw') or []) + (b.get('lines_raw') or [])
    return out


TAG_RE = re.compile(r'<m[0-9]+/>')


def flow_merge_prose_list(items):
    # first recursively flow-merge card inner items
    out_items = []
    for it in items:
        if isinstance(it, dict) and it.get('kind') == 'card':
            it = dict(it, items=flow_merge_prose_list(it.get('items', [])))
        out_items.append(it)
    out = []
    for it in out_items:
        if isinstance(it, dict) and it.get('kind') == 'prose' and out and isinstance(out[-1], dict) and out[-1].get('kind') == 'prose':
            prev = out[-1]
            praw = prev['raw'].strip()
            craw = it['raw'].strip()
            prev_bul = bool(re.match(r'^\s*(?:•|▪|▸|–)\s+', praw))
            cur_bul = bool(re.match(r'^\s*(?:•|▪|▸|–)\s+', craw))
            if not cur_bul:
                plain_p = TAG_RE.sub(' ', praw).strip()
                end_ch = plain_p[-1] if plain_p else ''
                starts_lower = bool(craw and craw[0].isascii() and craw[0].isalpha() and craw[0].islower())
                words_p = re.findall(r'[A-Za-z]+', plain_p)
                last_w = words_p[-1].lower() if words_p else ''
                ends_connect = bool(plain_p.endswith((',', ':')) or last_w in ('of', 'the', 'to', 'and', 'in', 'for', 'with', 'an', 'a', 'that', 'as', 'by', 'from'))
                if (prev_bul and (end_ch not in '.!?' or ends_connect)) or (not prev_bul and (ends_connect or (starts_lower and end_ch not in '.!?'))):
                    out[-1] = merge_raw_prose_pair(prev, it)
                    continue
        out.append(it)
    return out


def process():
    all_texts = {}  # id -> string? Use stable hash ids of raw strings
    chapters_out = []

    def reg_text(s):
        key = f't{len(all_texts):05d}'
        all_texts[key] = s
        return key

    def convert_prose_item(it):
        # ensure repls preserved; returns item with text_id and repls
        return {'kind': 'prose', 'text_id': reg_text(it['raw']), 'raw': it['raw'], 'lines_raw': it.get('lines_raw', [it['raw']]), 'lines_plain': it.get('lines_plain', [it['raw']]), 'repls': it['repls'], 'bbox': it['bbox']}

    for ch_num, fname, kind, title_cn, title_en in CHAPTERS:
        path = SRC_DIR / fname
        doc = pymupdf.open(path)
        reader = PdfReader(str(path))
        date_cn = find_date_cn(doc[0].get_text('text'))
        ch_obj = {
            'num': ch_num,
            'file': fname,
            'orig_pages': len(doc),
            'title_cn': title_cn,
            'title_en': title_en,
            'date_cn': date_cn,
            'kind': kind,
            'nodes': [],
        }
        if kind == 'beamer':
            labels = reader.page_labels
            groups = []
            cur = []
            last = None
            for i, lab in enumerate(labels):
                if cur and lab == last:
                    cur.append(i)
                else:
                    if cur:
                        groups.append(cur)
                    cur = [i]
                last = lab
            if cur:
                groups.append(cur)

            # select pages per frame group: final + earlier pages with unique lines (for \only derivation steps)
            sel_groups = []
            for gi, g in enumerate(groups):
                if gi == 0:
                    continue  # title slide replaced by chapter header
                def body_line_set(pi):
                    s = set()
                    for r in visual_rows(raw_lines(doc[pi])):
                        if r['bbox'][1] < 38 or r['bbox'][1] > 253:
                            continue
                        t = norm_nospace(r['text'])
                        if t:
                            s.add(t)
                    return s
                final_set = body_line_set(g[-1])
                union_set = set(final_set)
                extra = []
                for p in reversed(g[:-1]):
                    ls = body_line_set(p)
                    uniq = ls - union_set
                    # filter bullets/pure single symbols
                    strong = [u for u in uniq if len(u) > 3 and re.search(r'[A-Za-z0-9α-ωΑ-Ω]', u)]
                    if sum(len(x) for x in strong) > 10:
                        extra.append(p)
                    union_set |= ls
                extra.sort()
                sel_groups.append(g[-1:] + [] if not extra else sorted(set([g[-1]] + extra)))

            # bookmarks section mapping
            toc = doc.get_toc(simple=True)
            cur_sec = None
            cur_sub = None
            outline_kept = False
            for si, sel in enumerate(sel_groups):
                p1_last = sel[-1]
                last_page = doc[p1_last]
                # active bookmarks (only use bookmark target <= first page of frame? A section starting mid-frame applies to that frame)
                sec_now = None
                sub_now = None
                for lvl, t, pg in toc:
                    if pg - 1 <= sel[0] or pg - 1 <= p1_last:
                        if pg - 1 <= p1_last:
                            if lvl == 1:
                                sec_now = t
                                sub_now = None
                            elif lvl == 2:
                                sub_now = t
                if toc:
                    if sec_now and sec_now != cur_sec:
                        ch_obj['nodes'].append({'type': 'section', 'level': 1, 'text_id': reg_text(sec_now), 'raw': sec_now})
                        cur_sec = sec_now
                        cur_sub = None
                    if sub_now and sub_now != cur_sub:
                        ch_obj['nodes'].append({'type': 'section', 'level': 2, 'text_id': reg_text(sub_now), 'raw': sub_now})
                        cur_sub = sub_now

                page_item_lists = []
                frame_title = ''
                for p in sel:
                    ft, els = build_beamer_page_items(doc[p], set(), f'ch{ch_num:02d}_p{p+1}')
                    if ft and not frame_title:
                        frame_title = ft
                    page_item_lists.append(els)
                # outline slides: keep only first
                is_outline = frame_title.strip().lower() in ('outline', 'contents', '大纲') or (not frame_title and si == 1 and 'Outline' in doc[p1_last].get_text())
                if is_outline:
                    if outline_kept:
                        continue
                    outline_kept = True
                merged_els = merge_frame_pages(page_item_lists)
                # convert merged els to nodes items
                items_or_cards = []
                # convert cards into card nodes nested inside slide items, preserve order
                flow_items_only = flow_merge_prose_list([e['item'] for e in merged_els if e['type'] == 'item'])
                nonitem_els = [e for e in merged_els if e['type'] != 'item']
                merged_els = nonitem_els + [{'type': 'item', 'y': it.get('bbox', [0, 0])[1], 'item': it} for it in flow_items_only]
                merged_els.sort(key=lambda e: e.get('y', 0))
                for e in merged_els:
                    if e['type'] == 'item':
                        it = e['item']
                        if it['kind'] == 'prose':
                            items_or_cards.append(convert_prose_item(it))
                        elif it['kind'] == 'math':
                            items_or_cards.append({'kind': 'math', 'tex': it['tex'], 'text': it['text'], 'bbox': it['bbox'], 'page': it['page']})
                        elif it['kind'] == 'code':
                            items_or_cards.append({'kind': 'code', 'code': it['code'], 'text': it['text'], 'bbox': it['bbox'], 'page': it['page']})
                        else:
                            items_or_cards.append({'kind': 'crop', 'path': it['path'], 'width_pt': it['width_pt'], 'bbox': it['bbox'], 'page': it['page'], 'text': it['text']})
                    else:
                        card_items = []
                        for sub in flow_merge_prose_list(e['items']):
                            if sub['kind'] == 'prose':
                                card_items.append(convert_prose_item(sub))
                            elif sub['kind'] == 'math':
                                card_items.append({'kind': 'math', 'tex': sub['tex'], 'text': sub['text'], 'bbox': sub['bbox'], 'page': sub['page']})
                            elif sub['kind'] == 'code':
                                card_items.append({'kind': 'code', 'code': sub['code'], 'text': sub['text'], 'bbox': sub['bbox'], 'page': sub['page']})
                            else:
                                card_items.append({'kind': 'crop', 'path': sub['path'], 'width_pt': sub['width_pt'], 'bbox': sub['bbox'], 'page': sub['page'], 'text': sub['text']})
                        items_or_cards.append({
                            'kind': 'card',
                            'header_id': reg_text(e['raw']) if e['raw'] else None,
                            'header_raw': e['raw'],
                            'header_repls': e['repls'],
                            'color': e['color'],
                            'items': card_items,
                        })
                pages_str = f'{sel[0]+1}' if len(sel) == 1 else (f'{sel[0]+1}, {p1_last+1}' if len(sel) == 2 else f'{sel[0]+1}–{p1_last+1}')
                ch_obj['nodes'].append({
                    'type': 'slide',
                    'title_id': reg_text(frame_title) if frame_title else None,
                    'title_raw': frame_title,
                    'orig_pages': [p + 1 for p in sel],
                    'items': items_or_cards,
                })
        else:
            # PPT every page distinct; skip title page index 0
            counter = 0
            for pi in range(1, len(doc)):
                page = doc[pi]
                stitle, raw_items = ppt_slide_content(page)
                # render TEMPBOX/CROP boxes with chapter prefix
                raw_items = flow_merge_prose_list(raw_items)
                final_items = []
                for entry in raw_items:
                    if isinstance(entry, dict):
                        final_items.append(convert_prose_item(entry))
                    elif entry[0] == 'CODE':
                        rect = entry[1]
                        ctext = codefmt.code_text_from_rect(page, (rect.x0, rect.y0, rect.x1, rect.y1))
                        if ctext.strip():
                            final_items.append({'kind': 'code', 'code': ctext, 'bbox': list(rect), 'page': page.number + 1})
                    elif entry[0] == 'FIG':
                        rect = entry[1]
                        rel = f'ch{ch_num:02d}_fig_{counter:04d}.png'
                        info = crop_png(page, rect, ASSETS / rel)
                        info['path'] = 'assets/' + rel
                        info['kind'] = 'crop'
                        info['text'] = ''
                        final_items.append(info)
                        counter += 1
                ch_obj['nodes'].append({
                    'type': 'slide',
                    'title_id': reg_text(stitle) if stitle else None,
                    'title_raw': stitle,
                    'orig_pages': [pi + 1],
                    'items': final_items,
                    'ppt_direct': True,
                })
        chapters_out.append(ch_obj)
        print(f'Ch{ch_num} {fname}: nodes={len(ch_obj["nodes"])}')

    (WORK / 'document_raw.json').write_text(json.dumps({'chapters': chapters_out, 'texts': all_texts}, ensure_ascii=False, indent=2), encoding='utf-8')
    print('unique strings to translate:', len(all_texts))
    # write string list file
    (WORK / 'texts_to_translate.json').write_text(json.dumps(all_texts, ensure_ascii=False, indent=2), encoding='utf-8')


if __name__ == '__main__':
    process()
