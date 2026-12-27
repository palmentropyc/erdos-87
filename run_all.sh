#!/bin/sh
# Runs the two checks and the altered copies, which must fail. Exit code 0 only if everything behaves as expected.
# Needs Python 3 with networkx and mpmath (PYTHON=... chooses the interpreter). Under one minute, one thread.
cd "$(dirname "$0")" || exit 1
PY="${PYTHON:-python3}"
mkdir -p logs
st=0
good() { # name, program, arguments: exit code 0 and the final line "RESULT OK" are required
  n=$1; shift
  if "$PY" "$@" > "logs/$n.log" 2>&1 && [ "$(tail -n 1 "logs/$n.log")" = "RESULT OK" ]; then echo "ok        $n"
  else echo "FAILED    $n"; st=1; fi
}
bad() { # the altered copy must end with "RESULT FAILURES: ..." and exit code 1 (a crash does not count)
  n=$1; shift
  "$PY" "$@" > "logs/$n.log" 2>&1; c=$?
  if [ $c -eq 1 ] && tail -n 1 "logs/$n.log" | grep -q "^RESULT FAILURES"; then echo "rejected  $n (as expected)"
  else echo "FAILED    $n was not rejected"; st=1; fi
}
good exact             src/check_exact.py
good constants         src/check_constants.py
bad  exact_leaves      src/check_exact.py --mutate leaves
bad  exact_clique      src/check_exact.py --mutate clique
bad  exact_algebra     src/check_exact.py --mutate algebra
bad  exact_telescope   src/check_exact.py --mutate telescope
bad  constants_scaled  src/check_constants.py --scale 1.01
[ $st -eq 0 ] && echo "ALL CHECKS PASSED"
exit $st
