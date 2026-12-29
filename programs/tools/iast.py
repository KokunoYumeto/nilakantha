# -*- coding: utf-8 -*-
"""deva(s): a Sanskrit text in Latin transcription (IAST) -> Devanagari; lat(s): Devanagari -> IAST.   Claude Opus 5.6 at effort max, 28 Dec 2026"""
import re, unicodedata
V = {'a': ('अ', ''), 'ā': ('आ', 'ा'), 'i': ('इ', 'ि'), 'ī': ('ई', 'ी'), 'u': ('उ', 'ु'), 'ū': ('ऊ', 'ू'), 'ṛ': ('ऋ', 'ृ'), 'ṝ': ('ॠ', 'ॄ'), 'ḷ': ('ऌ', 'ॢ'), 'e': ('ए', 'े'), 'ai': ('ऐ', 'ै'), 'o': ('ओ', 'ो'), 'au': ('औ', 'ौ')}
C = dict(zip('k kh g gh ṅ c ch j jh ñ ṭ ṭh ḍ ḍh ṇ t th d dh n p ph b bh m y r l v ś ṣ s h'.split(), 'क ख ग घ ङ च छ ज झ ञ ट ठ ड ढ ण त थ द ध न प फ ब भ म य र ल व श ष स ह'.split()))
X = {'ṃ': 'ं', 'ḥ': 'ः', '~': 'ँ', "'": 'ऽ', '’': 'ऽ', '||': '॥', '|': '।'}; N = dict(zip('0123456789', '०१२३४५६७८९'))
def deva(s):
    s = unicodedata.normalize('NFC', s).lower(); out = []; i = 0; cons = False
    while i < len(s):
        for n in (2, 1):
            t = s[i:i + n]
            if t in C:
                if cons: out.append('्')
                out.append(C[t]); cons = True; break
            if t in V and not (t in ('ai', 'au') and False):
                out.append(V[t][1] if cons else V[t][0]); cons = False; break
            if t in X:
                if cons: out.append('्')
                out.append(X[t]); cons = False; break
        else:
            if cons: out.append('्')
            cons = False; out.append(N.get(s[i], s[i])); i += 1; continue
        i += n
    if cons: out.append('्')
    return ''.join(out)
RV = {v[0]: k for k, v in V.items()}; RM = {v[1]: k for k, v in V.items() if v[1]}; RC = {v: k for k, v in C.items()}; RX = {v: k for k, v in X.items() if k != '’'}; RN = {v: k for k, v in N.items()}
def lat(s):
    out = []; L = unicodedata.normalize('NFC', s).replace('ळ', 'ल')
    for i, c in enumerate(L):
        if c in RC: out.append(RC[c] + ('' if i + 1 < len(L) and (L[i + 1] in RM or L[i + 1] == '्') else 'a'))
        elif c == '्': continue
        else: out.append(RM.get(c) or RV.get(c) or RX.get(c) or RN.get(c) or c)
    return ''.join(out)
if __name__ == '__main__':
    import sys
    for t in ('atideśo nāma ye paratra vihitā dharmās', 'yatra yatra dhūmas tatrāgnir iti', 'pramāṇair arthaparīkṣaṇaṃ nyāyaḥ', 'gavaya iti', 'aikya auṣadha praüga'): print(deva(t), '|', lat(deva(t)))
