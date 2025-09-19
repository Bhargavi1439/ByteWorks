import re
from sentence_transformers import SentenceTransformer, util


model = SentenceTransformer('all-MiniLM-L6-v2')


# Simple heuristics: numeric mismatch, time mismatch, modal conflict
NUMBER_RE = re.compile(r"\b\d+(?:[\.,:]?\d+)?%?\b")




def find_contradictions(docs: list):
# naive pairwise compare across docs
    chunks = []
    for d in docs:
# split by sentences (very naive)
        sents = [s.strip() for s in d['text'].split('\n') if s.strip()][:200]
    for sent in sents:
        chunks.append({'doc': d['path'], 'text': sent})


# Build embeddings
texts = [c['text'] for c in chunks]
emb = model.encode(texts, convert_to_tensor=True)


conflicts = []
for i, a in enumerate(chunks):
# search top 3 similar sentences
    sims = util.semantic_search(emb[i:i+1], emb, top_k=5)[0]
    for s in sims:
        j = s['corpus_id']
        if i == j: continue
        b = chunks[j]
        if a['doc'] == b['doc']:
            continue
# heuristic numeric conflict
        nums_a = NUMBER_RE.findall(a['text'])
        nums_b = NUMBER_RE.findall(b['text'])
        if nums_a and nums_b and nums_a != nums_b:
            conflicts.append({
                'type': 'numeric',
                'text_a': a['text'],
                'text_b': b['text'],
                'confidence': float(s['score'])
        })
        else:
# if similarity high but not numeric, flag as possible semantic overlap
            if s['score'] > 0.6:
                conflicts.append({
                    'type': 'semantic',
                    'text_a': a['text'],
                    'text_b': b['text'],
                    'confidence': float(s['score'])
                })
# dedupe naive
def deduplicate_conflicts(conflicts):
    seen = set()
    out = []
    for c in conflicts:
        key = (c['text_a'], c['text_b'])
        if key in seen: 
            continue
        seen.add(key)
        out.append(c)

    return out