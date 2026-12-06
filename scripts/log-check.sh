#!/usr/bin/env bash
set -euo pipefail

report=${REPORT_PATH:-ci-output/static-analysis-report.md}
title=$1
shift
log=$(mktemp)
trap 'rm -f -- "$log"' EXIT

if "$@" 2>&1 | tee "$log"; then
    status=0
else
    status=$?
fi

{
    printf '\n## %s\n\n' "$title"
    printf 'Command: `'
    printf '%s' "$1"
    shift
    for argument in "$@"; do
        printf ' %s' "$argument"
    done
    printf '`\n\nExit code: **%s**\n\n' "$status"
    if [[ -s "$log" ]]; then
        printf '%s\n' '~~~text'
        cat "$log"
        printf '\n%s\n' '~~~'
    else
        printf '%s\n' 'No console output.'
    fi
} >> "$report"

exit "$status"
