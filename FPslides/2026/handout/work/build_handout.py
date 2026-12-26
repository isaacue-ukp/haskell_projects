import hashlib
import json
import re
import unicodedata
from pathlib import Path

from PIL import Image
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import codefmt

ROOT = Path(__file__).resolve().parents[4]
OUT = ROOT / 'FPslides/2026/handout'
WORK = OUT / 'work'
ASSETS = OUT / 'assets'

data = json.loads((WORK / 'document_raw.json').read_text(encoding='utf-8'))
tr = json.loads((WORK / 'translations.json').read_text(encoding='utf-8'))
texts = data['texts']

# Targeted manual polish for consistency
RAW_OVERRIDE = {
    'Review: Foldr': '复习：foldr',
    'Unfold': '展开（unfold）',
    'Homomorphisms on Lists': '列表上的同态',
    'Monoid 代数结构': 'Monoid（幺半群）代数结构',
}

def norm_radicals(s):
    return ''.join(unicodedata.normalize('NFKC', ch) if 0x2E80 <= ord(ch) <= 0x2FFF else ch for ch in s)


EXTRA_RAW_OVERRIDE = {
    'A function f of type A →A →B is defined to be an equality test when f x y returns tt if and only if x <m0/> y is provable.':
        '类型为 A → A → B 的函数 f 定义为相等测试，当且仅当 x <m0/> y 可证时 f x y 返回 tt。',
    'Laws on Conditional Forms': '条件形式的定律',
    'Thus,': '因此，',
    'That is,': '也就是说，',
    'That is': '也就是说',
}

def get_tr(tid):
    if not tid:
        return ''
    raw0 = texts.get(tid, '')
    if raw0 in EXTRA_RAW_OVERRIDE:
        t0 = EXTRA_RAW_OVERRIDE[raw0]
        return re.sub(r'<\s*m(\d+)\s*/\s*>', r'<m\1/>', t0).replace('O(n2)', 'O(n²)')
    raw = texts.get(tid, '')
    if raw in RAW_OVERRIDE:
        return RAW_OVERRIDE[raw]
    t = tr.get(tid, raw)
    t = t.replace('“Red”', '“红”').replace('“BLUE”', '“蓝”').replace('“YELLOW”', '“黄”')
    t = t.replace('“Red"', '“红”').replace('“BLUE"', '“蓝”').replace('“YELLOW"', '“黄”')
    t = t.replace('Bird Meertens 形式化', 'Bird–Meertens 形式化')
    t = norm_radicals(t)
    t = re.sub(r'<\s*m(\d+)\s*/\s*>', r'<m\1/>', t)
    t = t.replace('O(n2)', 'O(n²)').replace('荣誉准则', 'Horner 法则')
    return t


TAG_RE = re.compile(r'<m\d+/>')
URL_RE = re.compile(r'https?://[^\s，。；、）》）]+')


def render_md_rich(s, repls):
    pos = 0
    out = []
    for m in TAG_RE.finditer(s):
        key = m.group(0)[1:-2]
        before = s[pos:m.start()]
        out.append(esc_md_text(before))
        rep = repls.get(key, {})
        out.append(clean_math_tex(rep.get('md') or rep.get('tex') or ''))
        pos = m.end()
    out.append(esc_md_text(s[pos:]))
    res = ''.join(out)
    res = re.sub(r' {2,}', ' ', res)
    res = re.sub(r'\s+([，。；：、？！）])', r'\1', res)
    res = re.sub(r'（\s+', '（', res)
    return res.strip()


def esc_md_text(t):
    # URLs left bare or angle-bracket autolinked
    def url_rep(m):
        return m.group(0)
    parts = URL_RE.split(t)
    urls = URL_RE.findall(t)
    res = []
    for i, p in enumerate(parts):
        res.append(p.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('*', r'\*'))
        if i < len(urls):
            res.append(urls[i])
    return ''.join(res)


LATEX_ESC = {'\\': r'\textbackslash{}', '&': r'\&', '%': r'\%', '$': r'\$', '#': r'\#', '_': r'\_', '{': r'\{', '}': r'\}', '~': r'\textasciitilde{}', '^': r'\textasciicircum{}'}


def render_tex_rich(s, repls):
    pos = 0
    out = []
    for m in TAG_RE.finditer(s):
        key = m.group(0)[1:-2]
        before = s[pos:m.start()]
        out.append(tex_text_seg(before))
        rep = repls.get(key, {})
        out.append(clean_math_tex(rep.get('tex') or rep.get('md') or ''))
        pos = m.end()
    out.append(tex_text_seg(s[pos:]))
    res = ''.join(out)
    res = re.sub(r'[ \t]{2,}', ' ', res)
    res = re.sub(r'\s+([，。；：、？！）])', r'\1', res)
    res = re.sub(r'（\s+', '（', res)
    return res.strip()


STRAY_MATH = {'ˡ': r'{}^{\mathrm{l}}', 'ʳ': r'{}^{\mathrm{r}}', '∞': r'\infty', '≡': r'\equiv', '→': r'\to', '←': r'\leftarrow', '⊕': r'\oplus', '⊗': r'\otimes', 'λ': r'\lambda', 'α': r'\alpha', 'β': r'\beta', '≤': r'\le', '≥': r'\ge', '≠': r'\neq', '∗': '*', '×': r'\times', '⇓': r'\Downarrow', '↑': r'\uparrow'}


def tex_text_seg(t):
    parts = URL_RE.split(t)
    urls = URL_RE.findall(t)
    out = []
    for i, p in enumerate(parts):
        buf = ''
        run = []

        def flush_run():
            nonlocal run, buf
            if run:
                body = ' '.join(STRAY_MATH.get(ch, ch) for ch in run)
                buf += '$' + body + '$'
                run = []

        for c in p:
            if c in STRAY_MATH:
                run.append(c)
            else:
                flush_run()
                buf += LATEX_ESC.get(c, c)
        flush_run()
        out.append(buf)
        if i < len(urls):
            out.append(r'\url{' + urls[i] + '}')
    return ''.join(out)


def norm_nospace(s):
    return re.sub(r'\s+', '', s)


def perceptual_vec(path):
    im = Image.open(path).convert('L').resize((32, 16))
    return list(im.getdata()), im.size


def is_code_prose(it, translated):
    if re.search(r'[\u4e00-\u9fff]', translated):
        return False
    plain_lines = it.get('lines_plain') or []
    joined = '\n'.join(plain_lines)
    if 'http://' in joined or 'https://' in joined:
        return False
    if any(k in joined for k in ('Bird', 'University', 'Press', 'Conference', 'Monograph')):
        return False
    eq_lines = sum(1 for l in plain_lines if ('=' in l or '→' in l or '≡' in l) and len(l.strip()) > 1)
    if eq_lines >= 2:
        return True
    if re.match(r'^\s*(\+|\*|<-|[A-Za-z_][\w+\-*/=]*-[\w+\-*/=]+)\S*:', joined) and ('=' in joined or '→' in joined):
        return True
    if plain_lines and all(re.match(r'^(\?\d+|\.\w+|Goal|\S+[-–]\S+)\s*[:=]', l.strip()) for l in plain_lines if l.strip()) and len(plain_lines) >= 2:
        return True
    return False


SMALL_LABELS = {'problem:': '问题：', 'where': '其中', 'then': '则', 'otherwise': '否则'}


def bullet_level(s):
    if re.match(r'^\s*[•▪]\s+', s):
        return 0
    if re.match(r'^\s*[–-]\s+', s):
        return 1
    return None


def is_bullet_text(s):
    return bullet_level(s) is not None


def strip_bullet(s):
    return re.sub(r'^\s*(•|▪|▸|–|-)\s+', '', s, count=1)


def group_ppt_nodes(nodes):
    groups = []
    cur = None
    for n in nodes:
        if n['type'] != 'slide':
            groups.append(n)
            cur = None
            continue
        t = n.get('title_raw') or ''
        if not t:
            if cur is None:
                cur = {'title_raw': '', 'title_id': None, 'slides': [n]}
                groups.append(cur)
            else:
                cur['slides'].append(n)
            continue
        if cur is not None and cur.get('title_raw') == t and t != '':
            cur['slides'].append(n)
        else:
            cur = {'title_raw': t, 'title_id': n.get('title_id'), 'slides': [n]}
            groups.append(cur)
    # convert slide-group nodes into unified slide-like dict with merged items and page list
    out = []
    for g in groups:
        if 'slides' not in g:
            out.append(g)
            continue
        slides = g['slides']
        merged_items = []
        pvec = []  # perceptual vectors of accepted crops
        seen_prose = set()
        pages_all = []
        for s in slides:
            for p in s['orig_pages']:
                if p not in pages_all:
                    pages_all.append(p)
            for it in s['items']:
                if it['kind'] == 'prose':
                    key = norm_nospace(strip_bullet(it['raw']))
                    if key in seen_prose:
                        continue
                    seen_prose.add(key)
                    merged_items.append(it)
                elif it['kind'] in ('math', 'code'):
                    key = 'm_' + norm_nospace(it.get('tex', ''))[:160] if it['kind'] == 'math' else 'c_' + norm_nospace(it.get('code', ''))[:160]
                    if key in seen_prose:
                        continue
                    seen_prose.add(key)
                    merged_items.append(it)
                elif it['kind'] == 'crop':
                    fpath = OUT / it['path']
                    try:
                        vec, _ = perceptual_vec(fpath)
                    except Exception:
                        vec = None
                    dup = False
                    if vec is not None:
                        for v0, bw0, bh0 in pvec:
                            if bw0 and abs((it['width_pt'] / max(1, it['bbox'][3] - it['bbox'][1])) - bw0 / max(1, bh0)) < 0.25:
                                mad = sum(abs(a - b) for a, b in zip(vec, v0)) / len(vec)
                                if mad < 3.0:
                                    dup = True
                                    break
                    if dup:
                        continue
                    if vec is not None:
                        bh = it['bbox'][3] - it['bbox'][1]
                        pvec.append((vec, it['width_pt'], bh))
                    merged_items.append(it)
                else:
                    merged_items.append(it)
        out.append({
            'type': 'slide',
            'title_id': g.get('title_id'),
            'title_raw': g.get('title_raw', ''),
            'orig_pages': pages_all,
            'items': merged_items,
            'ppt_direct': True,
        })
    return out


def page_range_cn(pages):
    if not pages:
        return ''
    pages = sorted(set(pages))
    # compress consecutive ranges
    ranges = []
    start = prev = pages[0]
    for p in pages[1:]:
        if p == prev + 1:
            prev = p
        else:
            ranges.append((start, prev))
            start = prev = p
    ranges.append((start, prev))
    return '、'.join(f'{a}–{b}' if a != b else f'{a}' for a, b in ranges)


def crop_tex_width(it, is_ppt):
    w = it['width_pt']
    factor = 0.78 if is_ppt else 1.18
    wt = w * factor
    return round(min(wt, 465.0), 1)


# Markdown builders
md_lines = []


def translated_of(it):
    return it.get('pretranslated') or get_tr(it.get('text_id'))


def merge_prose_pair(a, b):
    import copy
    out = copy.deepcopy(a)
    a_repls = dict(a.get('repls', {}))
    b_repls = b.get('repls', {})
    used_nums = [int(k[1:]) for k in a_repls.keys() if re.fullmatch(r'm[0-9]+', k)]
    next_num = max(used_nums, default=-1) + 1

    b_map = {}

    def map_b(m):
        nonlocal next_num
        old_k = m.group(0)[1:-2]  # 'm0'
        if old_k not in b_map:
            while f'm{next_num}' in a_repls:
                next_num += 1
            nk = f'm{next_num}'
            next_num += 1
            b_map[old_k] = (nk, b_repls.get(old_k))
        return '<' + b_map[old_k][0] + '/>'

    b_raw_mapped = TAG_RE.sub(map_b, b['raw'])
    b_zh = get_tr(b.get('text_id'))
    b_zh_mapped = TAG_RE.sub(map_b, b_zh)

    new_repls = dict(a_repls)
    for old_k, (nk, val) in b_map.items():
        if val is not None:
            new_repls[nk] = val

    a_zh = translated_of(a)
    sep = ' '
    if a_zh and b_zh_mapped and (a_zh[-1] in '，、（(' or b_zh_mapped[0] in '，。；：、？！）)'):
        sep = ''
    out['pretranslated'] = (a_zh.rstrip() + sep + b_zh_mapped.lstrip()).strip()
    out['raw'] = (a['raw'].rstrip() + ' ' + b_raw_mapped.lstrip()).strip()
    out['repls'] = new_repls
    out['lines_plain'] = (a.get('lines_plain') or []) + (b.get('lines_plain') or [])
    out['lines_raw'] = (a.get('lines_raw') or []) + (b.get('lines_raw') or [])
    return out


def preprocess_items_for_flow(items):
    return items


JUST_PHRASE_MAP = {
    'map promotion': 'map 提升律',
    'given form for h': '给定的 h 形式',
    'distribute head over if': '将 head 分配到 if 上',
    'section notation': '分节记号',
    'expansion': '展开',
    'eta expansion': 'eta 展开',
    'property of right-to-left reduction': '自右向左归约的性质',
    'definition of mss': 'mss 的定义',
    'definition of segs': 'segs 的定义',
    'definition of insert': 'insert 的定义',
    'definition of head': 'head 的定义',
    'definition of K': 'K 的定义',
    'def. of K': 'K 的定义',
    'Horner’s rule': 'Horner 法则',
    'assumption': '假设',
    'by assumption': '由假设',
    'by induction': '由归纳法',
    'specification': '规约',
}


def clean_math_tex(tex):
    if not tex:
        tex = tex.replace('O(n2)', 'O(' + chr(110) + '^{2})' if False else 'O(n^{2})')
    return tex

    def clean_text_arg(m):
        inner = m.group(1)
        for k in sorted(JUST_PHRASE_MAP, key=len, reverse=True):
            if k.lower() in inner.lower():
                # replace case-insensitively
                inner = re.sub(re.escape(k), JUST_PHRASE_MAP[k], inner, flags=re.I)
        return r'\text{' + inner + '}'

    tex = re.sub(r'\\text\{([^}]*)\}', clean_text_arg, tex)
    tex = tex.replace(r'\mathrm{Fusing}', r'\text{融合过程}')
    tex = tex.replace(r'\mathrm{Thus},', r'\text{因此，}')
    tex = tex.replace(r'\mathrm{Thus}', r'\text{因此}')
    tex = tex.replace(r'\mathrm{That\ is,}', r'\text{也就是说，}')
    tex = tex.replace(r'\mathit{computations}.', r'\text{次计算。}')
    return tex


def clean_code_spacing(code):
    out_lines = []
    for ln in code.splitlines():
        ln = norm_radicals(ln)
        ln = re.sub(r'\bkeepx\b', 'keep x', ln)
        ln = re.sub(r'Set\s*(?=ℓ)', 'Set ', ln)
        ln = re.sub(r'Σ\s*(?=[A-Za-z])', 'Σ ', ln)
        ln = re.sub(r'([A-Za-z\]])\[\]', r'\1 []', ln)
        ln = re.sub(r'_\s*=\s*ℕ\s*_', '_=ℕ_', ln)
        # collapse inner runs of 2+ spaces on simple definition lines to single space (keep leading indent)
        m_ind = re.match(r'^(\s*)(.*)$', ln)
        ind, body = m_ind.group(1), m_ind.group(2)
        body = re.sub(r' {3,}', ' ', body)
        out_lines.append(ind + body.rstrip())
    return '\n'.join(out_lines)


def clean_remaining_items(items):
    import copy
    out = []
    i = 0
    while i < len(items):
        it = copy.deepcopy(items[i])
        if it['kind'] == 'code':
            c = it.get('code', '')
            if 't::=' in c and 'p::=' in c:
                it['code'] = 't ::= n | x | n x | t1 + t2 | p →t1; t2\np ::= t1 < t2 | t1 = t2 | ¬p | p1 ∧p2 | p1 ∨p2'
                out.append(it)
                # skip following stray grammar fragments on same slide if duplicated separately
                i += 1
                continue
            it['code'] = clean_code_spacing(c)
            out.append(it)
            i += 1
            continue
        if it['kind'] == 'math':
            it['tex'] = clean_math_tex(it.get('tex', ''))
            # connector-only math blocks convert to Chinese prose
            if it.get('tex', '').strip() in (r'\text{因此，}', r'\text{因此}', r'\mathit{Thus}\,', r'\mathrm{Fusing}', r'\text{也就是说，}'):
                it = {'kind': 'prose', 'zh_direct': '因此，' if '因此' in it['tex'] or 'Thus' in items[i].get('tex', '') else '融合过程'}
                out.append(it)
                i += 1
                continue
        if it['kind'] == 'prose':
            # merge trailing code-equation line into previous code block if it has no CJK and is an equation/Agda line
            t = translated_of(it)
            if out and out[-1]['kind'] == 'code' and not re.search(r'[\u4e00-\u9fff]', t):
                pls = [clean_code_spacing(l) for l in (it.get('lines_plain') or []) if l.strip()]
                added = False
                for pl in pls:
                    norm_pl = norm_nospace(pl)
                    if len(norm_pl) >= 4 and norm_pl not in norm_nospace(out[-1]['code']) and ('=' in pl or '∷' in pl or '::' in pl):
                        out[-1]['code'] += '\n' + pl
                        added = True
                if added and len(pls) > 0:
                    i += 1
                    continue
            # clean code spacing on lines_plain for is_code_prose rendering
            if it.get('lines_plain'):
                it['lines_plain'] = [clean_code_spacing(l) for l in it['lines_plain']]
        out.append(it)
        i += 1
    return out


def md_prose_item(it, inside_quote=False):
    if 'zh_direct' in it:
        return [it['zh_direct']]
    t = translated_of(it)
    md_rich = render_md_rich(t, it.get('repls', {}))
    if md_rich.startswith('['):
        md_rich = r'\[' + md_rich[1:]
    if is_code_prose(it, t):
        lines = [norm_radicals(l) for l in (it.get('lines_plain') or [re.sub(r'<m\d+/>', '', it['raw'])])]
        block = ['```text'] + [l.rstrip() for l in lines] + ['```']
        return block
    bullet = is_bullet_text(md_rich)
    if bullet:
        lvl = bullet_level(md_rich)
        return ['  ' * lvl + '- ' + strip_bullet(md_rich)]
    return [md_rich]


def fix_two_minor_passages(items):
    import copy
    items = [copy.deepcopy(x) for x in items]
    # 1) dedupe standalone POPL reference lines on tree parallelization slide items
    seen_popl = False
    deduped = []
    for it in items:
        if it.get('kind') == 'prose':
            t = translated_of(it)
            if 'POPL' in t and len(t.strip()) < 30:
                if seen_popl:
                    continue
                seen_popl = True
        deduped.append(it)
    items = deduped
    seen_zd = set()

    # 2) Ch25 fusion example Exercise card: replace fragment sentences with two clean Chinese sentences
    new_list = []
    for it in items:
        if it.get('kind') == 'card' and it.get('header_raw', '').strip() == 'Exercise':
            inner = it.get('items', [])
            # check if card has the known fragment patterns
            raws = ' '.join(x.get('raw', '') for x in inner if x.get('kind') == 'prose')
            if ('intermediatelist' in norm_nospace(raws)) or ('Wecansee' in raws) or ('intermediate list' in raws and 'rewrite' in raws):
                # preserve non-prose items if any; insert clean two-sentence paragraph at first prose position
                repl_items = []
                inserted = False
                for x in inner:
                    if x.get('kind') == 'prose':
                        if not inserted:
                            repl_items.append({'kind': 'prose', 'zh_direct': '上述计算中的中间列表是什么？若重写该定义，即可看出融合计算应用在何处。'}); seen_zd.add('上述计算中的中间列表是什么？若重写该定义，即可看出融合计算应用在何处。')
                            inserted = True
                        # drop all fragment prose items inside this exercise card (math/code/crop kept)
                    else:
                        repl_items.append(x)
                if not inserted:
                    repl_items.append({'kind': 'prose', 'zh_direct': '上述计算中的中间列表是什么？若重写该定义，即可看出融合计算应用在何处。'})
                # remove standalone leading '练习：' duplicate if card header already 练习? header is card title, fine
                it['items'] = repl_items
        new_list.append(it)
    # also handle fragment run at slide top level (outside Exercise card)
    out_final = []
    j = 0
    while j < len(new_list):
        it = new_list[j]
        if it.get('kind') == 'prose' and 'zh_direct' not in it:
            t = translated_of(it)
            if ('上述计算中的中间列表' in t or '融合计算在何处' in t or '融合计算' in t and '重写' in t or t.strip() == '定义。'):
                run = []
                while j < len(new_list) and new_list[j].get('kind') == 'prose':
                    tj = translated_of(new_list[j])
                    if ('上述计算' in tj or '重写' in tj or tj.strip() == '定义。' or '中间列表' in tj or '融合计算' in tj):
                        run.append(new_list[j]); j += 1
                    else:
                        break
                if run:
                    dup_adj = bool(out_final and out_final[-1].get('kind') == 'card' and '上述计算中的中间列表是什么' in str(out_final[-1].get('items', [])))
                    if '上述计算中的中间列表是什么？若重写该定义，即可看出融合计算应用在何处。' not in seen_zd:
                        out_final.append({'kind': 'prose', 'zh_direct': '上述计算中的中间列表是什么？若重写该定义，即可看出融合计算应用在何处。'})
                        seen_zd.add('上述计算中的中间列表是什么？若重写该定义，即可看出融合计算应用在何处。')
                    continue
        out_final.append(it)
        j += 1
    return out_final


def md_items(items, is_ppt):
    items = fix_two_minor_passages(clean_remaining_items(items))
    out = []
    i = 0
    while i < len(items):
        it = items[i]
        if it['kind'] == 'prose':
            t = translated_of(it)
            if is_bullet_text(t):
                # gather consecutive bullet prose items and normalize min bullet level to 0
                run = []
                while i < len(items) and items[i]['kind'] == 'prose' and is_bullet_text(translated_of(items[i])):
                    run.append(items[i])
                    i += 1
                lvls = [bullet_level(translated_of(r)) for r in run]
                min_l = min(lvls)
                while out and out[-1] == '':
                    out.pop()
                for r in run:
                    rich = render_md_rich(translated_of(r), r.get('repls', {}))
                    if rich.startswith('['):
                        rich = r'\[' + rich[1:]
                    lvl = bullet_level(rich)
                    adj = max(0, (lvl if lvl is not None else 0) - min_l)
                    out.append('  ' * adj + '- ' + strip_bullet(rich))
                out.append('')
                continue
            lines = md_prose_item(it)
            out.extend(lines)
            out.append('')
        elif it['kind'] == 'math':
            if it.get('tex', '').strip():
                out.extend(['$$', it['tex'], '$$', ''])
        elif it['kind'] == 'code':
            out.append('```agda')
            out.extend(it.get('code', '').splitlines())
            out.extend(['```', ''])
        elif it['kind'] == 'crop':
            lbl = SMALL_LABELS.get(it.get('text', '').strip())
            if lbl:
                out.append(lbl)
            else:
                out.append(f'![原课件图或复杂公式]({it["path"]})')
            out.append('')
        elif it['kind'] == 'card':
            hdr = get_tr(it.get('header_id')) if it.get('header_id') else ''
            sub = []
            if hdr:
                hdr_rich = render_md_rich(hdr, it.get('header_repls', {}))
                sub.extend([f'**{hdr_rich}**', ''])
            sub.extend(md_items(it['items'], is_ppt))
            while sub and sub[-1] == '':
                sub.pop()
            for l in sub:
                out.append('> ' + l if l else '>')
            out.append('')
        i += 1
    while out and out[-1] == '':
        out.pop()
    out.append('')
    return out


md_lines.append('**2026 函数式编程与 Agda 课程讲义合订本（第 16–28 章）**')
md_lines.append('')
md_lines.append('原作者：胡振江、张伟（北京大学计算机学院）')
md_lines.append('')
md_lines.append('## 编制说明')
md_lines.append('')
md_lines.append('- 本讲义整合自 2026 年课程官方发布的 Ch16–Ch28 共 13 份 Agda/函数式编程相关幻灯片 PDF（`FPslides/2026/slides/_agda`）。其中 Ch25《Fusion and Tupling》依据课程官网讲义页链接补齐，其余 12 份经核对与官网文件完全一致。')
md_lines.append('- 英文标题、正文讲解、例题与作业说明均翻译为中文；数学公式与推导步骤转写为 LaTeX 数学文本，Agda/Haskell 代码逐字符恢复为可选中、可复制的 Unicode 代码文本；仅网页截图、教材封面、Logo 与极少量复杂矢量图保留高清原图。')
md_lines.append('- 原 Beamer 课件同一页逐步显示动画已合并（最终完整状态保留；`\u005conly` 替换的推导步骤按顺序完整保留），重复的大纲页合并；连续同名 PPT 页合并为同一节并去除重复出现的代码框。每个主题处标注了对应的原课件页码以便对照。')
md_lines.append('- 中文翻译仅为准确传达英文讲解，代码、标识符、数学推导与原始版式元素保持原文不变。')
md_lines.append('')
md_lines.append('## 目录')
md_lines.append('')
for ch in data['chapters']:
    md_lines.append(f'- 第 {ch["num"]} 章 {ch["title_cn"]}（原课件 `{ch["file"]}`，共 {ch["orig_pages"]} 页）')
md_lines.append('')

# LaTeX builders
tex_body = []


def tex_prose_item(it, in_itemize=False):
    if 'zh_direct' in it:
        return [it['zh_direct'] + r'\par']
    t = translated_of(it)
    if is_code_prose(it, t):
        lines = [norm_radicals(l) for l in (it.get('lines_plain') or [it['raw']])]
        code = '\n'.join(l.rstrip() for l in lines)
        return [r'\begin{tcolorbox}[codebox]', r'\begin{Verbatim}[fontsize=\footnotesize, breaklines=true, breakanywhere=true]', code, r'\end{Verbatim}', r'\end{tcolorbox}']
    rich = render_tex_rich(t, it.get('repls', {}))
    if rich.startswith('['):
        rich = r'\relax{} ' + rich
    if is_bullet_text(rich):
        lvl = bullet_level(rich)
        return [f'ITEMBULLET{lvl}:' + strip_bullet(rich)]
    return [rich + r'\par']


def tex_items(items, is_ppt):
    items = fix_two_minor_passages(clean_remaining_items(items))
    out = []
    depth = 0
    last_item_ok = False  # True immediately after emitting an \item (safe to nest list after it)

    def close_list():
        nonlocal depth, last_item_ok
        while depth > 0:
            out.append(r'\end{itemize}')
            depth -= 1
        out.append('')
        last_item_ok = False

    i = 0
    while i < len(items):
        it = items[i]
        if it['kind'] == 'prose':
            t = translated_of(it)
            if is_bullet_text(t):
                run = []
                while i < len(items) and items[i]['kind'] == 'prose' and is_bullet_text(translated_of(items[i])):
                    run.append(items[i])
                    i += 1
                # close any previous list cleanly before normalized run? Merge into existing if open
                lvls = []
                for r in run:
                    rich = render_tex_rich(translated_of(r), r.get('repls', {}))
                    lvls.append(bullet_level(rich) or 0)
                min_l = min(lvls)
                adj_lvls = [max(0, l - min_l) for l in lvls]
                # cap adjacent level jumps to depth+1
                for r, al in zip(run, adj_lvls):
                    rich = render_tex_rich(translated_of(r), r.get('repls', {}))
                    if rich.startswith('['):
                        rich = r'\relax{} ' + rich
                    target = min(al + 1, depth + 1) if last_item_ok else 1
                    if not last_item_ok and depth > 0:
                        # previous item exists in open list at deeper level? if depth>0 we have item at current depth, can stay at depth
                        target = min(max(target, 1), depth)
                    while depth < target:
                        out.append(r'\begin{itemize}[leftmargin=1.8em,itemsep=2pt,topsep=2pt]')
                        depth += 1
                        last_item_ok = False
                    while depth > target:
                        out.append(r'\end{itemize}')
                        depth -= 1
                        last_item_ok = True  # returning to outer item's level, still inside an outer \item context
                    if not last_item_ok and depth == 0:
                        # shouldn't happen, ensure at least level 1 list
                        out.append(r'\begin{itemize}[leftmargin=1.8em,itemsep=2pt,topsep=2pt]')
                        depth = 1
                    out.append(r'\item ' + rich)
                    last_item_ok = True
                continue
            else:
                close_list()
                lines_t = tex_prose_item(it)
                out.extend(lines_t)
                out.append('')
        elif it['kind'] == 'math':
            close_list()
            m = (it.get('tex') or '').strip()
            if m:
                out.append(r'\Needspace{4\baselineskip}')
                if r'\begin{aligned}' in m:
                    m2 = m.replace(r'\begin{aligned}', r'\begin{align*}').replace(r'\end{aligned}', r'\end{align*}')
                    out.append(m2)
                else:
                    out.append(r'\[' + m + r'\]')
                out.append('')
        elif it['kind'] == 'code':
            close_list()
            code_txt = norm_radicals(it.get('code', ''))
            lines_c = code_txt.splitlines()
            maxlen = max((sum(2 if ord(c) > 0x2E80 else 1 for c in l) for l in lines_c), default=20)
            fs = min(9.5, max(7.2, 450.0 / max(1, maxlen * 0.602)))
            lh = fs + 2.6
            c1, c2, c3 = codefmt.pick_command_chars(code_txt)
            esc_code = codefmt.verbatim_escape_code(code_txt, delim=c1)
            out.append(r'\begin{tcolorbox}[codebox]')
            out.append(r'\begin{Verbatim}[fontsize=\fontsize{' + f'{fs:.2f}' + r'}{' + f'{lh:.2f}' + r'}\selectfont, commandchars={' + c1 + '}{' + c2 + '}{' + c3 + '}]')
            out.append(esc_code)
            out.append(r'\end{Verbatim}')
            out.append(r'\end{tcolorbox}')
            out.append('')
        elif it['kind'] == 'crop':
            close_list()
            lbl = SMALL_LABELS.get(it.get('text', '').strip())
            if lbl:
                out.append(lbl + r'\par')
            else:
                w = crop_tex_width(it, is_ppt)
                apath = it['path']
                out.append(r'\Needspace{6\baselineskip}' if w > 250 else r'\Needspace{4\baselineskip}')
                out.append(r'\begin{center}\includegraphics[width=' + f'{w}pt' + r']{' + apath + r'}\end{center}')
            out.append('')
        elif it['kind'] == 'card':
            close_list()
            hdr = get_tr(it.get('header_id')) if it.get('header_id') else ''
            style = {'red': 'slidecardred', 'green': 'slidecardgreen', 'blue': 'slidecardblue'}.get(it.get('color', 'red'), 'slidecardred')
            if hdr:
                ht = render_tex_rich(hdr, it.get('header_repls', {}))
                out.append(r'\begin{tcolorbox}[' + style + r', title={' + ht + r'}]')
            else:
                out.append(r'\begin{tcolorbox}[' + style + r']')
            out.extend(tex_items(it['items'], is_ppt))
            out.append(r'\end{tcolorbox}')
            out.append('')
        i += 1
    close_list()
    return out


# Note: beamer slide items include cards in n['items'] with kind='card'; md_items and tex_items handle them.

tex_body.append(r'\frontmatter')
tex_body.append(r'\begin{titlepage}')
tex_body.append(r'\centering')
tex_body.append(r'\vspace*{3cm}')
tex_body.append(r'{\Huge\bfseries\color{SlideRed} 函数式编程与 Agda 讲义\par}')
tex_body.append(r'\vspace{0.8cm}')
tex_body.append(r'{\LARGE 2026 年课程 Ch16–Ch28 合订中文本\par}')
tex_body.append(r'\vspace{2.2cm}')
tex_body.append(r'{\Large 原作者：胡振江、张伟\par}')
tex_body.append(r'\vspace{0.3cm}')
tex_body.append(r'{\large 北京大学计算机学院\par}')
tex_body.append(r'\vspace{2cm}')
tex_body.append(r'\begin{minipage}{0.88\textwidth}\small')
tex_body.append('本讲义依据课程官网 2026 年发布的 Ch16–Ch28 幻灯片整理翻译。英文讲解译为中文；数学公式转写为 LaTeX 数学文本，Agda/Haskell 代码恢复为 Unicode 代码文本，仅截图与复杂图示保留原图；逐步显示动画与重复大纲已合并。')
tex_body.append(r'\end{minipage}')
tex_body.append(r'\vfill')
tex_body.append(r'{\large 整理日期：2026 年 12 月 25 日\par}')
tex_body.append(r'\end{titlepage}')
tex_body.append(r'\tableofcontents')
tex_body.append(r'\clearpage')
tex_body.append(r'\mainmatter')

for ch in data['chapters']:
    is_ppt = ch['kind'] == 'ppt'
    md_lines.append(f'# 第 {ch["num"]} 章 {ch["title_cn"]}')
    md_lines.append('')
    md_lines.append(f'> 原课件：`{ch["file"]}`（共 {ch["orig_pages"]} 页）｜授课日期：{ch["date_cn"]}｜原作者：胡振江、张伟')
    md_lines.append('')

    tex_body.append(r'\setcounter{chapter}{' + str(ch['num'] - 1) + '}')
    tex_body.append(r'\chapter{' + ch['title_cn'] + '}')
    tex_body.append(r'\begin{tcolorbox}[metabox]')
    tex_body.append(f'原课件文件：\\texttt{{\\detokenize{{{ch["file"]}}}}}\\\\ 原课件总页数：{ch["orig_pages"]} 页\\\\ 授课日期：{ch["date_cn"]}\\\\ 原作者：胡振江、张伟（北京大学计算机学院）')
    tex_body.append(r'\end{tcolorbox}')

    nodes = group_ppt_nodes(ch['nodes']) if is_ppt else ch['nodes']
    last_sec = None
    for n in nodes:
        if n['type'] == 'section':
            t = get_tr(n['text_id'])
            if t == last_sec:
                continue
            last_sec = t
            lvl = n['level']
            md_lines.append(f'{"##" if lvl == 1 else "###"} {t}')
            md_lines.append('')
            tex_body.append((r'\section{' if lvl == 1 else r'\subsection{') + render_tex_rich(t, {}) + '}')
        elif n['type'] == 'slide':
            title = norm_radicals(get_tr(n.get('title_id')) if n.get('title_id') else '')
            pr = page_range_cn(n['orig_pages'])
            if title:
                title_md = render_md_rich(title, n.get('title_repls', {})) if n.get('title_repls') else title
                title_tex = render_tex_rich(title, n.get('title_repls', {}))
                if is_ppt:
                    md_lines.append(f'## {title_md}')
                    tex_body.append(r'\section{' + title_tex + '}')
                else:
                    md_lines.append(f'#### {title_md}')
                    tex_body.append(r'\slidehead{' + title_tex + '}')
                md_lines.append(f'<!-- 原课件页码：{pr} -->')
                md_lines.append('')
            md_lines.extend(md_items(n['items'], is_ppt))
            tex_body.extend(tex_items(n['items'], is_ppt))

assert len('\n'.join(md_lines)) > 50000, 'Markdown output unexpectedly small!'
assert '\n'.join(tex_body).count(r'\chapter{') == 13, 'Expected 13 chapters in LaTeX!'

PREAMBLE = r'''\documentclass[11pt,a4paper,oneside,openany]{ctexbook}
\usepackage[margin=2.2cm,headsep=0.6cm]{geometry}
\usepackage{graphicx,xcolor,amsmath,amssymb,unicode-math}
\setmathfont{Latin Modern Math}
\setmonofont[Path=D:/Dev/texlive/2026/texmf-dist/fonts/truetype/public/dejavu/, BoldFont=DejaVuSansMono-Bold.ttf]{DejaVuSansMono.ttf}
\usepackage[most]{tcolorbox}
\usepackage{enumitem}
\usepackage{fvextra}
\usepackage{fancyhdr}
\usepackage{needspace}
\usepackage[unicode=true,colorlinks=true,linkcolor=black,urlcolor=UrlBlue,bookmarksnumbered=true]{hyperref}

\definecolor{SlideRed}{RGB}{130,38,38}
\definecolor{SlideBg}{RGB}{251,242,242}
\definecolor{CardRed}{RGB}{133,38,38}
\definecolor{CardRedBg}{RGB}{248,240,240}
\definecolor{CardGreen}{RGB}{0,97,0}
\definecolor{CardGreenBg}{RGB}{236,246,236}
\definecolor{CardBlue}{RGB}{35,75,130}
\definecolor{CardBlueBg}{RGB}{238,244,252}
\definecolor{UrlBlue}{RGB}{20,70,150}
\definecolor{CodeBg}{RGB}{247,247,247}
\definecolor{MetaBg}{RGB}{246,246,248}

\hypersetup{urlcolor=UrlBlue, pdftitle={函数式编程与 Agda 讲义（2026 Ch16–Ch28 合订中文本）}, pdfauthor={胡振江、张伟}}

\setlength{\parindent}{0pt}
\setlength{\parskip}{4pt}
\linespread{1.15}
\allowdisplaybreaks[4]
\newcommand{\mbL}{\makebox[0.602em][c]{$\mathbb{L}$}}
\newcommand{\mbB}{\makebox[0.602em][c]{$\mathbb{B}$}}
\newcommand{\mbV}{\makebox[0.602em][c]{$\mathbb{V}$}}
\newcommand{\mel}{\makebox[0.602em][c]{$\ell$}}
\newcommand{\msq}{\makebox[0.602em][c]{$\square$}}
\newcommand{\msqu}{\makebox[0.602em][c]{$\sqcup$}}
\newcommand{\msqc}{\makebox[0.602em][c]{$\sqcap$}}

\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\small\color{gray}\nouppercase{\leftmark}}
\fancyfoot[C]{\small\thepage}
\renewcommand{\headrulewidth}{0.4pt}

\ctexset{
  chapter = {
    format = {\heiti\Huge\color{SlideRed}},
    name = {第,章},
    number = \arabic{chapter},
    afterskip = 18pt,
  },
  section = {
    format = {\heiti\Large\color{SlideRed}},
  },
  subsection = {
    format = {\heiti\large},
  }
}

\newcommand{\slidehead}[1]{\Needspace{9\baselineskip}\begin{tcolorbox}[enhanced, colback=SlideBg, colframe=SlideBg, boxrule=0pt, borderline west={3pt}{0pt}{SlideRed}, left=8pt, right=8pt, top=4pt, bottom=4pt, before skip=8pt, after skip=4pt]\bfseries\large\color{SlideRed}#1\end{tcolorbox}\par\nopagebreak}

\tcbset{
  slidecardred/.style={enhanced, breakable, colback=CardRedBg, colframe=CardRed, boxrule=0.6pt, arc=2pt, colbacktitle=CardRed, coltitle=white, fonttitle=\bfseries, left=8pt, right=8pt, top=5pt, bottom=5pt, toptitle=3pt, bottomtitle=3pt, before skip=8pt, after skip=8pt},
  slidecardgreen/.style={enhanced, breakable, colback=CardGreenBg, colframe=CardGreen, boxrule=0.6pt, arc=2pt, colbacktitle=CardGreen, coltitle=white, fonttitle=\bfseries, left=8pt, right=8pt, top=5pt, bottom=5pt, toptitle=3pt, bottomtitle=3pt, before skip=8pt, after skip=8pt},
  slidecardblue/.style={enhanced, breakable, colback=CardBlueBg, colframe=CardBlue, boxrule=0.6pt, arc=2pt, colbacktitle=CardBlue, coltitle=white, fonttitle=\bfseries, left=8pt, right=8pt, top=5pt, bottom=5pt, toptitle=3pt, bottomtitle=3pt, before skip=8pt, after skip=8pt},
  codebox/.style={enhanced, breakable, colback=CodeBg, colframe=gray!35, boxrule=0.4pt, arc=2pt, left=6pt, right=6pt, top=2pt, bottom=2pt, before skip=6pt, after skip=6pt},
  metabox/.style={enhanced, colback=MetaBg, colframe=gray!25, boxrule=0.4pt, arc=2pt, left=8pt, right=8pt, top=5pt, bottom=5pt},
}

\begin{document}
'''

full_tex = PREAMBLE + '\n'.join(tex_body) + '\n\\end{document}\n'
md_path = OUT / 'Agda_Handout_2026_Ch16-Ch28_zh.md'
tex_path = OUT / 'Agda_Handout_2026_Ch16-Ch28_zh.tex'
dup_s = '上述计算中的中间列表是什么？若重写该定义，即可看出融合计算应用在何处。'
nl = chr(10)
bs = chr(92)
md_text = nl.join(md_lines) + nl
md_text = md_text.replace('> ' + dup_s + nl + '>' + nl + '> ' + dup_s, '> ' + dup_s)
while (dup_s + nl + nl + dup_s) in md_text:
    md_text = md_text.replace(dup_s + nl + nl + dup_s, dup_s)
md_path.write_text(md_text, encoding='utf-8')
sep1 = nl + nl
sep2 = bs + 'par' + nl + nl
while (dup_s + sep1 + dup_s) in full_tex:
    full_tex = full_tex.replace(dup_s + sep1 + dup_s, dup_s)
while (dup_s + sep2 + dup_s) in full_tex:
    full_tex = full_tex.replace(dup_s + sep2 + dup_s, dup_s + bs + 'par')
tex_path.write_text(full_tex, encoding='utf-8')
print('wrote', md_path, md_path.stat().st_size, 'bytes')
print('wrote', tex_path, tex_path.stat().st_size, 'bytes')
