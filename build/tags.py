"""Shared helpers: one short access tag per entry, and the date each link was added.

TAGS lists the tags in display order. tag(label) maps the detailed access label kept in
data_en.json to one of them. build/added.json records the first day each URL appeared;
render.py adds today's date for any URL it does not know yet.
"""
import json, os, datetime, re

TAGS = ['Free', 'Freemium', 'Paid', 'Open source', 'Public domain', 'Open licence', 'Book', 'Visit', 'View only']
COLORS = {'Free': '2f6f5e', 'Freemium': '3b6ea8', 'Paid': '8a5a2b', 'Open source': '5b4b8a', 'Public domain': '4d7c0f',
          'Open licence': '0e7490', 'Book': '7c3a5c', 'Visit': 'a16207', 'View only': '6b7280', 'New': 'c2410c'}
NEW_DAYS = 30

def tag(label):
    l = label.lower()
    if l.startswith('book') or 'paid book' in l: return 'Book'
    if any(k in l for k in ['paid entry', 'reading room', 'by appointment', 'factory visits', 'fridays after']): return 'Visit'
    if l.startswith('view only') or l.startswith('view free'): return 'View only'
    if 'public domain' in l or 'cc0' in l or 'no known restrictions' in l or 'from nypl' in l: return 'Public domain'
    if 'cc by' in l or 'licence' in l and not l.startswith('paid') or 'non-commercial' in l and l.startswith('often'): return 'Open licence'
    if any(k in l for k in ['open source', '(mit)', 'agpl', 'open on github', '(ofl)', 'shadcn cli']) and not l.startswith('freemium'): return 'Open source'
    if any(k in l for k in ['freemium', 'free + ', 'free / paid', 'free and paid', 'free preview', 'free tier', 'free trial', 'free to try',
                            'for members', 'plus for', 'unsplash+', 'partly', 'paid tickets', 'free to audit', 'free + lifetime']) or l.startswith('free') and 'lifetime' in l: return 'Freemium'
    if l.startswith('paid') or 'subscription' in l or l.startswith('shop') or 'fees' in l or 'tuition' in l: return 'Paid'
    return 'Free'

def load_added(path):
    return json.load(open(path)) if os.path.exists(path) else {}

def update_added(path, urls):
    added = load_added(path)
    today = datetime.date.today().isoformat()
    for u in urls:
        added.setdefault(u, today)
    added = {u: added[u] for u in sorted(added) if u in set(urls)}
    json.dump(added, open(path, 'w'), indent=0, sort_keys=True)
    return added

def is_new(added, url, today=None):
    today = today or datetime.date.today()
    d = added.get(url)
    return bool(d) and (today - datetime.date.fromisoformat(d)).days < NEW_DAYS
