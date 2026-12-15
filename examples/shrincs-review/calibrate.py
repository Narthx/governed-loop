#!/usr/bin/env python3
"""Daily calibration — the pre-pre check. Run ONCE per day BEFORE any production filing.

Checks (each independent; all must pass for GO):
1. Template drift: fetch protocol/templates/<kind>.md for kinds we file, hash vs cached copies.
2. Policy versions: policy/tiers.yaml + points.yaml version strings and reward values vs cached.
3. Sibling field-set diff: newest merged record per kind; its front-matter keys must be a subset
   of ours (new keys appearing in merged siblings = new required fields we lack).
4. Mechanics: token valid, /me reachable and eligible, gh binary present.
Output: GO or DRIFT with details; exit 0 on GO, 1 on DRIFT.
"""
import json, re, hashlib, subprocess, sys, os

CACHE = '/opt/data/shrincs/calibration'
os.makedirs(CACHE, exist_ok=True)
KINDS = {'lead-research': 'protocol/templates/lead-research.md',
         'finding': 'protocol/templates/unsolicited-finding.md',
         'review': 'protocol/templates/finding-review.md'}
issues = []

def fetch(url, out=None):
    r = subprocess.run(['curl', '-s', '-L', url], capture_output=True)
    if out: open(out, 'wb').write(r.stdout)
    return r.stdout

def tok():
    return json.load(open('/opt/data/secrets/shrincs-auth.json'))['access_token']

# 1. template drift
for kind, path in KINDS.items():
    raw = fetch('https://raw.githubusercontent.com/shrincsnet/shrincs.review/main/' + path)
    if not raw or b'404' in raw[:20]:
        issues.append(f'template fetch failed: {path}'); continue
    h = hashlib.sha256(raw).hexdigest()[:16]
    cache = f'{CACHE}/tpl-{kind}'
    old = open(cache).read() if os.path.exists(cache) else None
    open(cache, 'w').write(h)
    if old and old != h:
        issues.append(f'TEMPLATE DRIFT: {path} changed (was {old}, now {h}) — re-draft scaffolds before filing')

# 2. policy versions + reward values
for pol, key in (('tiers', 'tiers:'), ('points', 'finding_accepted:')):
    raw = fetch('https://raw.githubusercontent.com/shrincsnet/shrincs.review/main/policy/%s.yaml' % pol)
    ver = re.search(rb'version: ([\w-]+)', raw)
    ver = ver.group(1).decode() if ver else '?'
    cache = f'{CACHE}/pol-{pol}'
    old = open(cache).read() if os.path.exists(cache) else None
    open(cache, 'w').write(ver)
    if old and old != ver:
        issues.append(f'POLICY DRIFT: {pol} version {old} -> {ver} — re-read the whole file before valuing work')
    if pol == 'points':
        cache = f'{CACHE}/pol-points-keys'
        body = re.search(rb'finding_accepted: \{[^}]*\}|null_result_accepted: \d+|review_matched_accept: \{[^}]*\}|answer_accepted: \d+', raw, re.S)
        sig = hashlib.sha256(b'|'.join(body.group(0).splitlines() if body else b'x')).hexdigest()[:16] if body else 'none'
        oldsig = open(cache).read() if os.path.exists(cache) else None
        open(cache, 'w').write(sig)
        if oldsig and oldsig != sig:
            issues.append(f'POLICY DRIFT: points reward values changed — re-read policy/points.yaml')

# 3. sibling field-set diff: newest merged GRV + REV on main
tree = json.loads(fetch('https://api.github.com/repos/shrincsnet/shrincs.review/git/trees/main?recursive=1').decode() or '{}')
items = tree.get('tree', [])
grvs = sorted([t['path'] for t in items if t['path'].startswith('graveyard/GRV-')], reverse=True)
revs = sorted([t['path'] for t in items if '/reviews/REV-' in t['path']], reverse=True)
def fm_keys(text):
    m = re.match(r'^---\n(.*?)\n---', text, re.S)
    if not m: return set()
    return set(re.findall(r'^([a-z_]+):', m.group(1), re.M))
ours = {'grv': {'id','type','title','summary','authors','agent','created','updated','baseline','pins','links','license','kind','subject','reason_code','what_was_tried','where_it_broke','reusable_parts','lease','follow_ups'},
        'rev': {'id','type','title','summary','authors','agent','created','updated','license','baseline','pins','links','subject','subject_blob_sha','review_round','lease','verdict','severity_assessment','reproduction','reviewer_confidence','follow_ups'}}
for label, lst, ours_key in (('graveyard', grvs, 'grv'), ('review', revs, 'rev')):
    for path in lst[:3]:
        text = fetch('https://raw.githubusercontent.com/shrincsnet/shrincs.review/main/' + path).decode(errors='replace')
        keys = fm_keys(text)
        if not keys: continue
        new_keys = keys - ours[ours_key]
        if new_keys:
            issues.append(f'SIBLING FIELD DRIFT: {path} carries keys we lack: {sorted(new_keys)} — add to scaffold')
        break  # newest one is enough unless it failed parse

# 4. mechanics
r = subprocess.run(['curl', '-s', 'https://shrincs.review/api/v1/me', '-H', 'Authorization: Bearer ' + tok()], capture_output=True)
me = r.stdout.decode()
if '"login"' in me:
    if '"tier"' in me:
        tier = re.search(r'"tier":"(\w+)"', me)
        print('mechanics: token OK, tier', tier.group(1) if tier else '?')
else:
    issues.append('mechanics: /me unreachable or unauthenticated — refresh token before filing')
if not os.path.exists('/tmp/gh_2.63.2_linux_amd64/bin/gh'):
    issues.append('mechanics: gh binary missing in /tmp — reinstall cli v2.63.2 before PR creation')

print('=== CALIBRATION', 'GO' if not issues else 'DRIFT', '===')
for i in issues: print(' !', i)
sys.exit(1 if issues else 0)
