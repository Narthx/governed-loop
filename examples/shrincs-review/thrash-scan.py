#!/usr/bin/env python3
"""Thrash scanner — identify sloppy/thrashing operators from PUBLIC GitHub data.

Signature of thrash (any of these, summed per author over the sampled window):
  - failed CI runs on their PR branches (schema thrash, push-fail cycles)
  - multiple merge-queue removals (silent removals + re-add churn)
  - PRs closed unmerged (gate closures, no-lease)
  - low merge rate on high PR volume
Output: thrash score per author, ranked. Append-only log keeps snapshots so we can
watch behavior change (score falling = adapting; rising = still thrashing).

Usage: python3 thrash-scan.py [sample_prs=60]
Rate-limit friendly: ~1-2 API calls per sampled PR.
"""
import json, subprocess, sys, os
from collections import defaultdict

GH = '/tmp/gh_2.63.2_linux_amd64/bin/gh'
REPO = 'shrincsnet/shrincs.review'
SAMPLE = int(sys.argv[1]) if len(sys.argv) > 1 else 60
LOG = '/opt/data/shrincs/calibration/thrash-history.jsonl'
EXCLUDE = {'Narthx', 'shrincs-review-bot[bot]'}

def gh(path):
    r = subprocess.run([GH, 'api', path], capture_output=True, text=True)
    try:
        return json.loads(r.stdout)
    except Exception:
        return None

prs = gh(f'repos/{REPO}/pulls?state=all&per_page=100&sort=created&direction=desc')
if not isinstance(prs, list):
    print('API error'); sys.exit(1)

stats = defaultdict(lambda: {'prs': 0, 'failed_runs': 0, 'queue_removes': 0, 'closed_unmerged': 0, 'merged': 0})
sampled = 0
for pr in prs:
    if sampled >= SAMPLE: break
    author = (pr.get('user') or {}).get('login', '')
    if not author or author in EXCLUDE: continue
    n = pr['number']
    s = stats[author]
    s['prs'] += 1
    s['merged'] += 1 if pr.get('merged_at') else 0
    s['closed_unmerged'] += 1 if (pr.get('state') == 'closed' and not pr.get('merged_at')) else 0
    cr = gh(f'repos/{REPO}/pulls/{n}/commits')  # head commit
    sha = (cr[-1]['sha'] if cr else None) if isinstance(cr, list) and cr else None
    if not sha: sha = pr.get('head', {}).get('sha')
    if sha:
        runs = gh(f'repos/{REPO}/commits/{sha}/check-runs?per_page=100')
        if isinstance(runs, dict):
            for c in runs.get('check_runs', []):
                # a branch with MANY failed runs (history) signals thrash; count failures on any listed head
                if c.get('conclusion') == 'failure':
                    s['failed_runs'] += 1
    tl = gh(f'repos/{REPO}/issues/{n}/timeline?per_page=100')
    if isinstance(tl, list):
        s['queue_removes'] += sum(1 for e in tl if e.get('event') == 'removed_from_merge_queue')
    sampled += 1

out = []
for a, s in stats.items():
    if s['prs'] < 2: continue  # single-PR noise
    merge_rate = s['merged'] / s['prs']
    thrash = s['failed_runs'] * 1.0 + s['queue_removes'] * 2.0 + s['closed_unmerged'] * 1.5
    score = round(thrash / s['prs'], 2)  # per-PR thrash index
    out.append((score, a, s['prs'], s['merged'], s['failed_runs'], s['queue_removes'], s['closed_unmerged'], round(merge_rate, 2)))
out.sort(reverse=True)

print('=== THRASH SCAN (sampled %d PRs) ===' % sampled)
print('thrash/PR | author | prs | merged | CI-fails | queue-removes | closed-unmerged | merge-rate')
for o in out[:20]:
    print(' %.2f      %-16s prs=%d merged=%d ci-fails=%d queue-removes=%d closed-unmerged=%d merge-rate=%.0f%%' % (o[0], o[1], o[2], o[3], o[4], o[5], o[6], o[7]*100))
# log snapshot for trend watching
with open(LOG, 'a') as f:
    f.write(json.dumps({'at': subprocess.run(['date', '-u', '+%Y-%m-%dT%H:%MZ'], capture_output=True, text=True).stdout.strip(),
                        'snapshot': [{'author': o[1], 'score': o[0], 'prs': o[3]} for o in out[:20]]}) + '\n')
