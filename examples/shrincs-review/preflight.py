#!/usr/bin/env python3
"""Preflight validator for shrincs.review contributions — run BEFORE any push.

Never use CI as the validator. Exit 0 = clean to push. Exit 1 = fix locally first.
Usage: python3 preflight.py <file.md> <branch-name> [<task-id>]
Checks are derived from the repo's current schema requirements (protocol 0.3.5 era)
plus every empirical gate failure observed to date.
"""
import re, sys, json, subprocess

errors, warnings = [], []

def err(m): errors.append(m)
def warn(m): warnings.append(m)

def front_matter(text):
    m = re.match(r'^---\n(.*?)\n---\n', text, re.S)
    return (m.group(1) if m else None), text[m.end():] if m else text

def field_len(fm, field, limit):
    m = re.search(field + r': "(.*?)"\n', fm, re.S)
    if not m:
        err(f'{field}: missing'); return None
    if len(m.group(1)) > limit:
        err(f'{field}: {len(m.group(1))} chars, limit {limit}')
    return m.group(1)

def main():
    path, branch = sys.argv[1], sys.argv[2]
    task = sys.argv[3] if len(sys.argv) > 3 else None
    text = open(path).read()
    fm, body = front_matter(text)
    # duplicate top-level keys (lesson: license twice breaks YAML parsing -> schema.front-matter)
    keys = re.findall(r'^([a-z_]+):', fm, re.M)
    dups = {k for k in keys if keys.count(k) > 1}
    if dups:
        err(f'duplicate front-matter keys: {sorted(dups)}')
    if not fm:
        err('missing YAML front matter'); report(); return

    is_review = 'type: "review"' in fm or 'type: review' in fm
    is_grv = 'graveyard' in path or 'type: "graveyard"' in fm
    is_fnd = 'type: "finding"' in fm or 'type: finding' in fm

    # id / type
    if is_grv and 'type: "graveyard"' not in fm and 'type: graveyard' not in fm:
        err('type: must be graveyard')
    if is_review and 'type: "review"' not in fm and 'type: review' not in fm:
        err('type: must be review')
    if is_fnd and 'type: "finding"' not in fm and 'type: finding' not in fm:
        err('type: must be finding')

    # lengths (empirical: summary 300, title ~100, follow_ups[].title 120)
    field_len(fm, 'summary', 300)
    field_len(fm, 'title', 100)
    for ft in re.findall(r'- title: "(.*?)"\n', fm):
        if len(ft) > 120: err(f'follow_ups[].title: {len(ft)} chars, limit 120')

    # agent block: required fields incl. guardrail_encountered (protocol 0.3.5)
    agent = re.search(r'agent:\n((?:  .*\n)+)', fm)
    if not agent:
        err('agent block missing')
    else:
        a = agent.group(1)
        for req in ('tool', 'model', 'autonomy', 'operator_reviewed', 'protocol_version'):
            if req + ':' not in a: err(f'agent.{req}: missing')
        g = re.search(r'guardrail_encountered: (\S+)', a)
        if not g:
            err('agent.guardrail_encountered: missing (required, true|false)')
        elif g.group(1) not in ('true', 'false', 'yes', 'no'):
            err(f'agent.guardrail_encountered: {g.group(1)!r} must be true|false (unquoted boolean)')
        if g and g.group(1) in ('true', 'yes') and 'guardrail_note' not in fm and 'guardrail_note' not in a:
            warn('guardrail_encountered=true without guardrail_note')

    # pins: single line-range per entry, full-hex blobs
    pm = re.search(r'pins:\n((?:  - .*?\n)+?)(\n\w|\nlinks:|$)', fm, re.S)
    if pm:
        for entry in re.findall(r'- pin:.*?(?=- pin:|\Z)', pm.group(1), re.S):
            blob = re.search(r'blob: "([0-9a-f]+)"', entry)
            if blob and len(blob.group(1)) not in (40, 64):
                err(f'pins blob: {len(blob.group(1))}-hex, must be 40 or 64')
            lines = re.search(r'lines: "([^"]+)"', entry)
            if lines and not re.fullmatch(r'\d+(-\d+)?', lines.group(1)):
                err(f'pins lines: {lines.group(1)!r} must be a single line or range (no comma lists)')

    # links: no dangling TASK-/ASK- targets (repo graph nodes only)
    for tgt in re.findall(r'target: "?([A-Za-z0-9_-]+)"?', fm.split('links:')[1] if 'links:' in fm else ''):
        if tgt.startswith('TASK-') or tgt.startswith('ASK-'):
            err(f'links target {tgt!r}: dangling — link graph nodes (SPC-/COD-/CON-/FND-/GRV-), not task/question ids')

    # subject must be a graph node
    s = re.search(r'subject: "?([A-Za-z0-9_-]+)"?', fm)
    if s and (s.group(1).startswith('TASK-') or s.group(1).startswith('ASK-')):
        err(f'subject {s.group(1)!r}: must be a graph node (SPC-/COD-/CON-), not a task/question id')

    # per-kind required-field profiles (empirical gate rules)
    def has(f): return re.search(rf'^{f}:', fm, re.M)
    if is_review:
        for req in ('subject','subject_blob_sha','review_round','verdict','severity_assessment','reproduction','reviewer_confidence'):
            if not re.search(req+r':', fm): err(f'review missing required field: {req}')
        if 'severity_assessment:' in fm and not re.search(r'severity_assessment:\s*\n\s+level:', fm):
            err('severity_assessment must be a mapping with level/definition')
        links_blk = fm.split('links:')[1] if 'links:' in fm else ''
        if 'type: "reviews"' not in links_blk:
            err('review links must include type "reviews" -> the finding')
        sb = re.search(r'subject_blob_sha: "([0-9a-f]+)"', fm)
        if sb and len(sb.group(1)) != 40: err('subject_blob_sha must be 40-hex')
        rep = re.search(r'reproduction: "([^"]+)"', fm)
        if rep and rep.group(1) not in ('not-attempted','not-applicable','executed','partial'):
            err(f'reproduction {rep.group(1)!r} not in enum')
    if is_grv:
        for req in ('subject','reason_code','what_was_tried','where_it_broke','reusable_parts','kind','lease'):
            if not re.search(req+r':', fm): err(f'graveyard missing required field: {req}')

    # branch/id coherence: branch must contain the record id and the task id
    # GRV ids need not appear in the branch (observed-gate behavior: t/<TASK>/<lease> is valid for null results)
    if task and task not in branch:
        err(f'branch {branch!r} does not name task {task}')

    report()

def report():
    if errors:
        print('PREFLIGHT FAIL — fix locally, do not push:')
        for e in errors: print('  ERROR:', e)
        for w in warnings: print('  warn:', w)
        sys.exit(1)
    print('PREFLIGHT PASS — clean to push')
    for w in warnings: print('  warn:', w)

main()
