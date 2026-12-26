import json, glob, re
from difflib import SequenceMatcher

def norm(t):
    return re.sub(r'\s+', ' ', (t or '')).strip()

def duplicate(a, b):
    a, b = norm(a), norm(b)
    if not a or not b:
        return False
    if a == b or a in b or b in a:
        return True
    if min(len(a), len(b)) / max(len(a), len(b)) > 0.6:
        return SequenceMatcher(None, a, b).ratio() > 0.88
    return False

for path in sorted(glob.glob('tafsir_majma_*.json')):
    data = json.load(open(path, encoding='utf-8'))
    removed = 0
    i = 0
    while i < len(data):
        j = i
        while j + 1 < len(data) and duplicate(data[j].get('text', ''), data[j + 1].get('text', '')):
            j += 1
        if j > i:
            group = data[i:j + 1]
            longest_text = max((x.get('text', '') for x in group), key=lambda t: len(norm(t)))
            for x in group[1:]:
                if norm(x.get('text', '')):
                    removed += 1
                x['text'] = ''
            group[0]['text'] = longest_text
        i = j + 1
    json.dump(data, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print(path, 'removed:', removed)
