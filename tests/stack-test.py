"""Checks for `stack save` and `stack check`, in a throwaway copy of the hub.

Run: python3 ~/.agents/tests/stack-test.py
STACK_HUB and STACK_CLAUDE_VIEW point into a temporary folder, and stack skips the GitHub push
and the registry page for such a hub, so the live hub and ~/.claude/skills are never touched.
A person answering "y" at a terminal is played by the test, inside that copy only.
"""
import contextlib
import importlib.machinery
import importlib.util
import io
import os
import shutil
import subprocess
import sys
import tempfile

REAL = os.path.expanduser('~/.agents')
TMP = tempfile.mkdtemp(prefix='stack-test-')
HUB = os.path.join(TMP, 'hub')
subprocess.run(['git', 'clone', '-q', REAL, HUB], check=True)
os.environ['STACK_HUB'] = HUB
os.environ['STACK_CLAUDE_VIEW'] = os.path.join(TMP, 'claude-skills')
os.makedirs(os.environ['STACK_CLAUDE_VIEW'])

loader = importlib.machinery.SourceFileLoader('stack', os.path.join(REAL, 'bin', 'stack'))
stack = importlib.util.module_from_spec(importlib.util.spec_from_loader('stack', loader))
loader.exec_module(stack)
assert stack.HUB == HUB, 'the test must run against the copy'


def git(*args):
    return subprocess.run(['git', '-C', HUB, *args], check=True, capture_output=True, text=True).stdout


class Terminal(io.StringIO):
    def isatty(self):
        return True


def quietly(fn, *args):
    out = Terminal()
    with contextlib.redirect_stdout(out):
        fn(*args)
    return out.getvalue()


# start from a clean copy: link views made and committed
quietly(stack.links)
git('add', '-A')
git('-c', 'user.name=test', '-c', 'user.email=test@example.invalid', 'commit', '-q', '--allow-empty', '-m', 'test: start')

failures = []

# 1. check reports uncommitted changes instead of crashing
with open(os.path.join(HUB, 'README.md'), 'a') as f:
    f.write('\nan uncommitted line\n')
for name in ('check_secrets', 'check_guards', 'check_exports', 'check_mirror'):
    setattr(stack, name, lambda: 0)  # these read the live machine, not the hub
try:
    out = quietly(stack.cmd_check, ['--no-registry'])
    if 'uncommitted changes in the hub' not in out:
        failures.append('check: did not report the uncommitted change')
except Exception as e:
    failures.append(f'check: crashed with {type(e).__name__}: {e}')
git('checkout', '--', 'README.md')

# 2. saving a new skill also commits its Codex link
skill = os.path.join(HUB, 'library', 'dev', 'stack-test-skill')
os.makedirs(skill)
with open(os.path.join(skill, 'SKILL.md'), 'w') as f:
    f.write('---\nname: stack-test-skill\ndescription: Use when testing stack save\n---\n\n# Test skill\n')
stack.input = lambda prompt='': 'y'
sys.stdin = Terminal()
os.environ['GIT_AUTHOR_NAME'] = os.environ['GIT_COMMITTER_NAME'] = 'test'
os.environ['GIT_AUTHOR_EMAIL'] = os.environ['GIT_COMMITTER_EMAIL'] = 'test@example.invalid'
stack.ENV.update({k: os.environ[k] for k in ('GIT_AUTHOR_NAME', 'GIT_COMMITTER_NAME', 'GIT_AUTHOR_EMAIL', 'GIT_COMMITTER_EMAIL')})
quietly(stack.cmd_save, ['stack-test-skill', '-m', 'test: new skill'])
if not os.path.islink(os.path.join(HUB, 'skills', 'stack-test-skill')):
    failures.append('save: the Codex link was not made')
if not git('ls-files', 'skills/stack-test-skill').strip():
    failures.append('save: the Codex link of the new skill is not committed')
left = git('status', '--porcelain').strip()
if left:
    failures.append(f'save: left uncommitted: {left}')

shutil.rmtree(TMP)
for f in failures:
    print('FAIL', f)
print('OK' if not failures else f'{len(failures)} failure(s)')
sys.exit(1 if failures else 0)
