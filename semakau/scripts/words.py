import json, re
_t = json.load(open('/home/user/hyperframes/semakau/timeline.json'))
LINES = _t['lines']
WORDS = [(w['w'], w['s'], w['e']) for u in LINES for w in u['words']]


def _n(s):
    return re.sub(r'[^\w]', '', s.replace(',', '').replace('़', ''))


def w(text, after=0.0):
    """start time of first word containing `text` at/after `after`."""
    k = _n(text)
    for word, s, e in WORDS:
        if s >= after - 0.01 and k in _n(word):
            return s
    raise KeyError(f'{text} after {after}')


def we(text, after=0.0):
    k = _n(text)
    for word, s, e in WORDS:
        if s >= after - 0.01 and k in _n(word):
            return e
    raise KeyError(text)


def line(sub, after=0.0):
    for u in LINES:
        if u['start'] >= after - 0.01 and sub in u['text']:
            return u['start'], u['end']
    raise KeyError(sub)
