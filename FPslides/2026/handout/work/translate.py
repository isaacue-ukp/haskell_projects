import concurrent.futures
import json
import os
import re
import time
import urllib.request
from pathlib import Path

WORK = Path(__file__).resolve().parent
texts = json.loads((WORK / 'texts_to_translate.json').read_text(encoding='utf-8'))
raw_cache_path = WORK / 'raw_translations.json'
raw_cache = json.loads(raw_cache_path.read_text(encoding='utf-8')) if raw_cache_path.exists() else {}

cache = {}

FIXED = {
    'Outline': '大纲', 'Exercise': '练习', 'Exercises': '练习', 'Homework': '作业',
    'Example': '例', 'Examples': '例', 'Homomorphism': '同态', 'Fusion': '融合',
    'Tupling': '元组化', 'Fusion and Tupling': '融合与元组化',
    'Automatic Parallelization': '自动并行化', 'Parallelizing List Functions': '列表函数的并行化',
    'Parallelizing Tree Functions': '树函数的并行化', 'Specification and Implementation': '规约与实现',
    'Problem Solving': '问题求解', 'Program Calculation': '程序演算',
    'Zhenjiang Hu, Wei Zhang': '胡振江，张伟', 'School of Computer Science': '计算机学院',
    'School of Computer Scieence': '计算机学院', 'Peking University': '北京大学',
    'School of Computer Science, Peking University': '北京大学计算机学院',
    'School of Computer Scieence, Peking University': '北京大学计算机学院',
}
for tid, s in texts.items():
    if s.strip() in FIXED:
        cache[tid] = FIXED[s.strip()]
    elif tid not in cache and (not re.search(r'[A-Za-z]', s) or re.fullmatch(r'https?://\S+', s.strip())):
        cache[tid] = s.strip() if s.strip().startswith('http') else s


def norm_tags(s):
    return re.sub(r'<\s*m(\d+)\s*/\s*>', r'<m\1/>', s)


def valid_pair_check(src, tgt):
    if not isinstance(tgt, str) or not tgt.strip():
        return False
    src_n = norm_tags(src)
    tgt_n = norm_tags(tgt)
    src_tags = sorted(set(re.findall(r'<m[0-9]+/>', src_n)))
    tgt_tags = sorted(set(re.findall(r'<m[0-9]+/>', tgt_n)))
    if src_tags != tgt_tags:
        return False
    src_words = re.findall(r'[A-Za-z]{2,}', src_n)
    tgt_cjk = [c for c in tgt_n if 0x4E00 <= ord(c) <= 0x9FFF]
    if len(src_words) >= 20 and len(tgt_cjk) < 6:
        return False
    return True


for tid, s in texts.items():
    if s in raw_cache and tid not in cache:
        cand = raw_cache[s]
        if isinstance(cand, str) and valid_pair_check(s, cand):
            cache[tid] = cand

SYS = '''你是北京大学胡振江、张伟《函数式编程与 Agda》课程讲义的专业译者。把课件里的英文标题和讲解段落准确、通顺、简洁地翻译成简体中文，用于正式中文讲义。语气专业自然。

硬性规则：
1. 输入是一个 JSON 数组，每个元素形如 {"id": "t00123", "text": "..."}。只输出一个 JSON 对象，形如 {"translations": {"t00123": "译文", ...}}。
   - 返回字典的键集合必须与输入所有元素的 id 完全一致（一个不多、一个不少），每个值是对应那条 text 的完整译文。
   - 逐条独立完整翻译，不得合并两条、不得截断句子（哪怕原文很长，也要把整句从句译完整）。绝不按顺序凑数，必须按 id 对应。
2. 形如 <m0/>、<m1/> 的标签是公式或代码占位符：必须全部原样保留在该条译文中（可调整位置），不可遗漏、增造或改写标签名。标签对应公式代码本身不翻译。
3. 输入若已是中文为主（仅夹代码标识符或术语），原样返回。纯网址保留不变。作业题里的函数名（day, nextday, increase, quad, mss, foldr, reverse 等）保留英文。
4. 不要自加原文没有的英文括号注释或省略号。原文末尾无句号则译文不加句号。句中/句末冒号在中文句子里写成全角“：”。
5. 统一术语：
- specification=规约；problem solving=问题求解；program calculation=程序演算；calculational programming=计算式编程
- Bird Meertens Formalism=Bird–Meertens 形式化（BMF）；人名、文献引用标号（PLDI、POPL、ICFP、JFP、BMF 编号）保留原样
- homomorphism=同态；fusion=融合；tupling=元组化；fold、foldr、unfold、map、filter、sum、id 等作函数名时保留英文
- maximum segment sum=最大段和；maximum marking=最大标记；automatic parallelization=自动并行化；weak inverse=弱逆；weak right inverse=弱右逆；conditional linear equation=条件线性方程
- program derivation=程序推导；equational reasoning=等式推理；proof assistant=证明助手；datatype=数据类型；constructor=构造子；polymorphic=多态；structural induction=结构归纳法
- quadratic program 在此指“平方时间复杂度的程序”（绝非二次规划）；linear time=线性时间
- Example=例；Exercise=练习；Homework=作业；Definition=定义；Theorem=定理；Lemma=引理；Proof=证明；Solution=解答；Idea=思路；Outline=大纲
- 人名 Zhenjiang Hu, Wei Zhang=胡振江，张伟；School of Computer Science, Peking University=北京大学计算机学院；Peking University=北京大学；日期 December 25, 2026=2026年12月25日'''


def call_api_dict(pairs):
    # pairs: list of (tid, src_text)
    payload = {
        'model': 'deepseek-chat',
        'messages': [
            {'role': 'system', 'content': SYS},
            {'role': 'user', 'content': json.dumps([{'id': tid, 'text': s} for tid, s in pairs], ensure_ascii=False)},
        ],
        'temperature': 0.1,
        'response_format': {'type': 'json_object'},
        'max_tokens': 8192,
    }
    key = os.environ['DEEPSEEK_API_KEY']
    last_err = None
    for attempt in range(4):
        try:
            req = urllib.request.Request(
                'https://api.deepseek.com/chat/completions',
                data=json.dumps(payload).encode('utf-8'),
                headers={'Content-Type': 'application/json', 'Authorization': 'Bearer ' + key},
            )
            with urllib.request.urlopen(req, timeout=120) as r:
                res = json.loads(r.read().decode('utf-8'))
            data = json.loads(res['choices'][0]['message']['content'])
            tr_map = data.get('translations')
            expected_ids = set(tid for tid, _ in pairs)
            if isinstance(tr_map, dict) and set(tr_map.keys()) == expected_ids:
                out_map = {}
                ok_all = True
                for tid, src in pairs:
                    val = norm_tags(str(tr_map[tid]))
                    if valid_pair_check(src, val):
                        out_map[tid] = val
                    else:
                        ok_all = False
                return out_map, ok_all
            last_err = RuntimeError('id set mismatch or non-dict')
        except Exception as e:
            last_err = e
        time.sleep(1.5 + attempt * 2)
    # partial results fallback: return whatever passed and let recursive caller handle missing ones
    raise last_err


def translate_pairs(pairs):
    try:
        out_map, _ = call_api_dict(pairs)
    except Exception:
        if len(pairs) == 1:
            # single item retry up to 3 times already inside call_api; as last resort return original
            return {pairs[0][0]: pairs[0][1]}, 1
        mid = len(pairs) // 2
        r1, n1 = translate_pairs(pairs[:mid])
        r2, n2 = translate_pairs(pairs[mid:])
        r1.update(r2)
        return r1, n1 + n2

    # handle items that failed tag/length check: retry them individually in smaller sub-batches
    bad = [(tid, s) for tid, s in pairs if tid not in out_map]
    # also call_api_dict filtered out invalid pairs, find which are missing from out_map
    retry_fallback_count = 0
    if bad and len(pairs) > 1:
        mid = len(pairs) // 2
        # split bad items among two recursive calls
        b_mid = max(1, len(bad) // 2)
        r1, n1 = translate_pairs(bad[:b_mid])
        r2, n2 = translate_pairs(bad[b_mid:])
        out_map.update(r1)
        out_map.update(r2)
        retry_fallback_count += (n1 + n2)
    elif bad and len(pairs) == 1:
        # already retried by call_api_dict (4 attempts); keep original to avoid infinite loop
        out_map[bad[0][0]] = bad[0][1]
        retry_fallback_count += 1
    return out_map, retry_fallback_count


todo = [(tid, s) for tid, s in texts.items() if tid not in cache]
batch_size = 22
batches = []
for i in range(0, len(todo), batch_size):
    batch = todo[i:i + batch_size]
    batches.append((len(batches), batch))

results = {}
total_fallbacks = 0


def run_batch(item):
    bi, batch = item
    out_map, nfb = translate_pairs(batch)
    results.update(out_map)
    return bi, len(batch), nfb


with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
    for bi, n, nfb in pool.map(run_batch, batches):
        print(f'batch {bi}: n={n}, fallbacks={nfb}', flush=True)
        total_fallbacks += nfb

missing = [tid for tid in texts if tid not in cache and tid not in results]
if missing:
    raise RuntimeError(f'missing translations for {len(missing)} items')

cache.update(results)
for tid in texts:
    if not isinstance(cache.get(tid), str):
        raise RuntimeError(f'bad cached value for {tid}')

raw_out = {texts[tid]: val for tid, val in cache.items() if tid in texts}
raw_cache_path.write_text(json.dumps(raw_out, ensure_ascii=False, indent=2), encoding='utf-8')
WORK.joinpath('translations.json').write_text(json.dumps(cache, ensure_ascii=False, indent=2), encoding='utf-8')
print(f'done. total={len(texts)}, cached={len(cache)}, new_fallbacks={total_fallbacks}')
