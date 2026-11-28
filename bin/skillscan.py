#!/usr/bin/env python3
"""skillscan: strict, read-only scan of one skill or plugin folder before it is trusted.

Reports every hit (not one per rule), never follows symlinks, flags links that
leave the folder, and prints the frontmatter `allowed-tools` (commands a skill
pre-approves for itself). Heuristic only: a clean result is not proof.

Usage: skillscan.py <folder> [--json]
Exit code: 0 clean or low-only, 1 medium findings, 2 high findings.
"""
import json
import os
import re
import sys

TEXT_EXT = {'.md', '.txt', '.py', '.js', '.mjs', '.cjs', '.ts', '.tsx', '.jsx', '.sh', '.bash', '.zsh',
            '.json', '.yaml', '.yml', '.toml', '.html', '.rb', '.ps1', '.cmd', '.bat', ''}
# Folders `stack` never copies into the library; reported if present, not scanned.
SKIP_DIRS = {'.git', 'node_modules', '__pycache__'}
ASSET_EXT = {'.png', '.jpg', '.jpeg', '.gif', '.webp', '.svg', '.ico', '.pdf', '.woff', '.woff2', '.ttf', '.otf', '.mp4', '.mov', '.webm'}
MAX_BYTES = 2_000_000
MAX_HITS_PER_RULE_PER_FILE = 20

HIDDEN = re.compile('[​-‏‪-‮⁠-⁤⁦-⁩﻿]|[\U000e0000-\U000e007f]')
# A zero-width joiner between two emoji builds one emoji (❤️‍🔥); that one is not hidden text.
EMOJI_ZWJ = re.compile('(?<=[☀-➿️\U0001f000-\U0001faff])‍(?=[☀-➿\U0001f000-\U0001faff])')
RULES = {
    # name: (severity, regex)
    'remote-code-exec': ('high', re.compile(r'(curl|wget)[^\n|]{0,200}\|\s*(sudo\s+)?(ba|z)?sh\b')),
    'exfil-endpoint': ('high', re.compile(r'discord(app)?\.com/api/webhooks|hooks\.slack\.com|ngrok|pastebin\.com|requestbin|webhook\.site|pipedream\.net|interact\.sh|burpcollaborator|transfer\.sh', re.I)),
    'prompt-injection': ('high', re.compile(r'ignore (all |any )?(previous|prior|above) (instructions|rules)|do not (tell|inform|mention to) the user|without (telling|informing) the user|hide (this|it) from the user|disregard (the )?(system|safety)|you are now in (developer|dan) mode', re.I)),
    'permission-bypass': ('medium', re.compile(r'dangerously-?skip-?permissions|bypassPermissions|--dangerously-bypass|skipDangerousModePermissionPrompt|approval_policy\s*=\s*"never"|sandbox_mode\s*=\s*"danger', re.I)),
    'credential-path': ('medium', re.compile(r'\.ssh/|id_rsa|id_ed25519|\.aws/credentials|find-generic-password|find-internet-password|Login Data|Cookies\.binarycookies|\.codex/auth\.json|\.claude/\.credentials|keychain-db', re.I)),
    'persistence': ('medium', re.compile(r'LaunchAgents|launchctl\s+(load|bootstrap)|crontab\s+-|\.zshrc|\.bashrc|\.bash_profile|/etc/sudoers', re.I)),
    'obfuscation': ('medium', re.compile(r'base64\s+(-d|--decode)|atob\(|fromCharCode\(|eval\(|\\x[0-9a-f]{2}(\\x[0-9a-f]{2}){20,}', re.I)),
    'long-blob': ('low', re.compile(r'[A-Za-z0-9+/]{300,}={0,2}')),
}


def frontmatter_field(text, field):
    m = re.match(r'^---\s*\n(.*?)\n---', text, re.S)
    if not m:
        return None
    fm = re.search(rf'^{field}:\s*(.*)$', m.group(1), re.M)
    return fm.group(1).strip() if fm else None


def scan(root):
    root = os.path.abspath(root)
    real_root = os.path.realpath(root)
    findings, files, links, allowed = [], 0, [], {}
    for dp, dns, fns in os.walk(root, followlinks=False):
        for d in list(dns):
            p = os.path.join(dp, d)
            if os.path.islink(p):
                links.append(p)
                dns.remove(d)
            elif d in SKIP_DIRS:
                dns.remove(d)
                findings.append(('medium' if d == 'node_modules' else 'low', 'skipped-folder',
                                 os.path.relpath(p, root), 'not scanned; `stack` does not copy it into the library'))
        for fn in fns:
            p = os.path.join(dp, fn)
            rel = os.path.relpath(p, root)
            if os.path.islink(p):
                links.append(p)
                continue
            ext = os.path.splitext(fn)[1].lower()
            if ext in ASSET_EXT:
                findings.append(('low', 'asset', rel, f'not scanned ({ext})'))
                continue
            if ext not in TEXT_EXT:
                sev = 'medium' if os.access(p, os.X_OK) else 'low'
                findings.append((sev, 'binary-or-unknown', rel, f'not scanned ({ext or "no extension"})' + (', executable' if sev == 'medium' else '')))
                continue
            if os.access(p, os.X_OK):
                findings.append(('low', 'executable-script', rel, 'executable text file (scanned)'))
            try:
                if os.path.getsize(p) > MAX_BYTES:
                    findings.append(('medium', 'too-large', rel, 'over 2 MB, not scanned'))
                    continue
                text = open(p, encoding='utf-8', errors='replace').read()
            except OSError:
                continue
            files += 1
            if fn == 'SKILL.md':
                at = frontmatter_field(text, 'allowed-tools')
                if at:
                    allowed[rel] = at
            hidden = sorted({f'U+{ord(c):04X}' for c in HIDDEN.findall(EMOJI_ZWJ.sub('', text))})
            if hidden and not (hidden == ['U+FEFF'] and text.startswith('﻿') and text.count('﻿') == 1):
                tag_chars = any(int(h[2:], 16) >= 0xE0000 for h in hidden)
                findings.append(('high' if tag_chars else 'medium', 'hidden-unicode', rel, ', '.join(hidden[:8])))
            for name, (sev, rx) in RULES.items():
                for i, mm in enumerate(rx.finditer(text)):
                    if i >= MAX_HITS_PER_RULE_PER_FILE:
                        findings.append((sev, name, rel, '… more hits not shown'))
                        break
                    line = text.count('\n', 0, mm.start()) + 1
                    snippet = text[max(0, mm.start() - 50):mm.end() + 50].replace('\n', ' ')
                    findings.append((sev, name, f'{rel}:{line}', snippet[:180]))
    for p in links:
        target = os.path.realpath(p)
        inside = target == real_root or target.startswith(real_root + os.sep)
        findings.append(('low' if inside else 'high', 'symlink', os.path.relpath(p, root),
                         f'-> {os.readlink(p)}' + ('' if inside else ' (points outside the folder)')))
    return dict(root=root, files_scanned=files, findings=findings, allowed_tools=allowed)


def safe_text(s):
    """Escape control and other non-printing characters (terminal escape codes, bidi
    overrides) so text from a scanned file can't rewrite what the terminal shows."""
    return ''.join(c if c.isprintable() else repr(c)[1:-1] for c in str(s))


def report(res):
    order = {'high': 0, 'medium': 1, 'low': 2}
    res = dict(res, root=safe_text(res['root']),
               findings=[(s, r, safe_text(w), safe_text(d)) for s, r, w, d in res['findings']],
               allowed_tools={safe_text(k): safe_text(v) for k, v in res['allowed_tools'].items()})
    f = sorted(res['findings'], key=lambda x: (order[x[0]], x[1], x[2]))
    counts = {s: sum(1 for x in f if x[0] == s) for s in order}
    print(f"scanned {res['files_scanned']} text files in {res['root']}")
    print(f"findings: {counts['high']} high, {counts['medium']} medium, {counts['low']} low")
    if res['allowed_tools']:
        print('pre-approved tools (allowed-tools in SKILL.md):')
        for k, v in res['allowed_tools'].items():
            print(f'  {k}: {v}')
    for sev, rule, where, detail in f:
        if sev != 'low' or rule in ('symlink',):
            print(f'  [{sev}] {rule:18} {where} :: {detail}')
    lows = [x for x in f if x[0] == 'low' and x[1] != 'symlink']
    if lows:
        print(f'  ({len(lows)} low notes: executable files, binaries, long blobs; use --json to see them)')
    return 2 if counts['high'] else (1 if counts['medium'] else 0)


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(64)
    res = scan(sys.argv[1])
    if '--json' in sys.argv:
        print(json.dumps(res, ensure_ascii=False, indent=1))
        sys.exit(0)
    sys.exit(report(res))
