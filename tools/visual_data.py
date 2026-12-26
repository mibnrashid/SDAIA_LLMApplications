"""visual_data.py: real numbers for the moving pictures of Day 2, taken from the saved vectors of Lab 2A.

    python tools/visual_data.py       writes visuals/data/day2.js   (no requests, always the same result)

The map squeezes 3,072 directions into two with t-SNE. Neighbours and scores are
calculated with the full vectors, never with the flat map.
"""
import json
import math
import os
import re
import sys
from collections import Counter

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
sys.path.insert(0, 'labs')
from rules import load_sections  # noqa: E402

S = load_sections()
IDS = [s['id'] for s in S]
RV = json.load(open('labs/saved/rule_vectors.json'))['vectors']
QV = json.load(open('labs/saved/question_vectors.json', encoding='utf-8'))['vectors']
G = [json.loads(l) for l in open('data/kfupm/golden_questions.jsonl', encoding='utf-8')]


def words(t):
    return re.findall(r'[a-z0-9+]+|[\u0621-\u064a]+', t.lower())


W = {s['id']: words(s['title'] + ' ' + s['text']) for s in S}
DF = Counter(w for ws in W.values() for w in set(ws))
AVG = sum(map(len, W.values())) / len(W)


def keyword(q, i):
    total = 0
    for w in set(words(q)):
        n = W[i].count(w)
        if n:
            total += math.log(1 + (len(W) - DF[w] + .5) / (DF[w] + .5)) * n * 2.5 / (n + 1.5 * (.25 + .75 * len(W[i]) / AVG))
    return total


def tsne(X, perplexity=9, steps=1500, seed=4):
    X = X / np.linalg.norm(X, axis=1, keepdims=True)
    D = 2 - 2 * X @ X.T
    n = len(X)
    P = np.zeros((n, n))
    for i in range(n):
        lo, hi, d = 1e-9, 1e9, np.delete(D[i], i)
        b = 1.0
        for _ in range(60):
            p = np.exp(-(d - d.min()) * b)
            p /= p.sum()
            h = -np.sum(p * np.log(p + 1e-12))
            if h > math.log(perplexity):
                lo, b = b, b * 2 if hi > 1e8 else (b + hi) / 2
            else:
                hi, b = b, (b + lo) / 2
        P[i, np.arange(n) != i] = p
    P = (P + P.T) / (2 * n)
    Y = np.random.default_rng(seed).normal(0, 1e-2, (n, 2))
    V = np.zeros_like(Y)
    for t in range(steps):
        q = 1 / (1 + ((Y[:, None] - Y[None]) ** 2).sum(-1))
        np.fill_diagonal(q, 0)
        Q = q / q.sum()
        g = 4 * (((P * (8 if t < 200 else 1) - Q) * q)[:, :, None] * (Y[:, None] - Y[None])).sum(1)
        V = (.5 if t < 200 else .8) * V - 12 * g
        Y = Y + V
    return Y


X = np.array([RV[i] for i in IDS] + [QV[g['id']] for g in G])
Y = tsne(X)
Y = (Y - Y.min(0)) / (Y.max(0) - Y.min(0))
unit = X / np.linalg.norm(X, axis=1, keepdims=True)
C = unit @ unit.T
rules = [dict(id=s['id'], title=s['title'], text=s['text'], old=s['outdated'], x=round(float(Y[k, 0]), 3), y=round(float(Y[k, 1]), 3)) for k, s in enumerate(S)]
questions = []
for k, g in enumerate(G):
    row = C[len(S) + k, :len(S)]
    m = sorted(range(len(S)), key=lambda j: -row[j])
    kw = {i: keyword(g['question'], i) for i in IDS}
    w = sorted(IDS, key=lambda i: -kw[i])
    best = max(row[j] for j in range(len(S)) if not S[j]['outdated'])
    questions.append(dict(id=g['id'], q=g['question'], right=g['sources'], x=round(float(Y[len(S) + k, 0]), 3), y=round(float(Y[len(S) + k, 1]), 3),
                          meaning=[[IDS[j], round(float(row[j]), 2)] for j in m[:20]], words=[[i, round(kw[i], 2)] for i in w[:20]], best=round(float(best), 3)))
os.makedirs('visuals/data', exist_ok=True)
with open('visuals/data/day2.js', 'w', encoding='utf-8', newline='\n') as f:
    f.write('/* made by tools/visual_data.py from the saved vectors of Lab 2A */\nvar DAY2 = ' + json.dumps(dict(rules=rules, questions=questions), ensure_ascii=False, separators=(',', ':')) + ';\n')
near = np.argsort(((Y[len(S):, None] - Y[None, :len(S)]) ** 2).sum(-1), 1)[:, :3]
print('questions whose nearest rule on the flat map is one of the real top 3:', sum(IDS[near[k][0]] in [a for a, _ in q['meaning'][:3]] for k, q in enumerate(questions)), 'of', len(G))
for q in questions:
    print(q['id'], q['best'], q['right'], [a for a, _ in q['meaning'][:3]], q['words'][:3])
