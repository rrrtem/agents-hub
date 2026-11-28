#!/bin/sh
# Tests for bin/with-secrets. Run it yourself in a terminal:
#
#   sh ~/.agents/tests/with-secrets-test.sh
#
# It uses throwaway Keychain items (service "agents-stack-test") holding dummy values,
# and a temporary copy of the wrapper with its own allowlist. Both are removed at the end.
# Your real secrets (service "agents-stack") are never read.
set -u
hub=$(CDPATH='' cd -- "$(dirname -- "$0")/.." && pwd -P)
S=agents-stack-test
T=$(mktemp -d)
cleanup() {
  for n in GEMINI_API_KEY DUMMY_TOKEN; do /usr/bin/security delete-generic-password -s "$S" -a "$n" >/dev/null 2>&1; done
  rm -rf "$T"
}
trap cleanup EXIT INT TERM

mkdir -p "$T/bin" "$T/rules"
cp "$hub/bin/with-secrets" "$T/bin/with-secrets"
cp "$hub/rules/secrets.allow" "$T/rules/secrets.allow"
printf 'DUMMY_TOKEN\t/usr/bin/env\n' >> "$T/rules/secrets.allow"
for n in GEMINI_API_KEY DUMMY_TOKEN; do
  printf 'add-generic-password -U -s %s -a %s -l %s/%s -j test -w dummy-value-0123456789\n' "$S" "$n" "$S" "$n" \
    | /usr/bin/security -i >/dev/null 2>&1
done
W="$T/bin/with-secrets"
export STACK_KEYCHAIN_SERVICE="$S"
srv=$(grep '^GEMINI_API_KEY	' "$T/rules/secrets.allow" | head -1 | cut -f2)

pass=0 fail=0
check() { # description expected actual
  if [ "$2" = "$3" ]; then pass=$((pass + 1)); echo "PASS  $1"; else fail=$((fail + 1)); echo "FAIL  $1 (got $3, expected $2)"; fi
}

"$W" GEMINI_API_KEY -- /usr/bin/env >/dev/null 2>&1
check "refuses to hand a secret to env" 77 $?

"$W" GEMINI_API_KEY -- "/tmp/a
GEMINI_API_KEY	$srv" >/dev/null 2>&1
check "refuses a newline trick in the command" 64 $?

"$W" GEMINI_API_KEY -- "$(basename "$srv")" >/dev/null 2>&1
check "refuses a relative command" 64 $?

"$W" GEMINI_API_KEY -- "$srv" --extra >/dev/null 2>&1
check "refuses extra arguments" 77 $?

"$W" 'A;B' -- "$srv" >/dev/null 2>&1
check "refuses a bad variable name" 64 $?

out=$(PYTHONPATH=/tmp/x NODE_OPTIONS=--require=/tmp/x LD_PRELOAD=/tmp/x PYTHONWARNINGS=ignore::evil.X \
      RESOLVE_SCRIPT_LIB=/tmp/x.dylib SOME_OTHER_VAR=1 PATH="/tmp/evil:$PATH" \
      "$W" DUMMY_TOKEN -- /usr/bin/env 2>/dev/null)
echo "$out" | grep -qE '^(PYTHONPATH|NODE_OPTIONS|LD_PRELOAD|PYTHONWARNINGS|RESOLVE_SCRIPT_LIB|SOME_OTHER_VAR)='
check "drops inherited variables outside the keep list" 1 $?
echo "$out" | grep -q '^PATH=.*/tmp/evil'
check "starts the server with a fixed PATH" 1 $?
echo "$out" | grep -qx 'DUMMY_TOKEN=dummy-value-0123456789'
check "passes the secret to an allowed command" 0 $?

# The real allowed server should start and answer an MCP handshake.
( printf '%s\n' '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"test","version":"0"}}}'; sleep 8 ) \
  | "$W" GEMINI_API_KEY -- "$srv" > "$T/out" 2>/dev/null &
pid=$!
sleep 10
kill "$pid" 2>/dev/null
grep -q '"serverInfo"' "$T/out"
check "starts the allowed server ($(basename "$srv")) and it answers" 0 $?

echo
echo "$pass passed, $fail failed"
[ "$fail" -eq 0 ]
