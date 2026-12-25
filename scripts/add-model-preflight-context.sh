#!/bin/sh
# Injects a model preflight check into every Claude Code, Codex, and Cowork turn.
#
# POSIX port of Add-ModelPreflightContext.ps1 for hosts without pwsh, such as Cowork and most macOS
# and Linux machines. The comment-based help in that script documents the behavior and the rules
# file contract; this port must emit the same additionalContext, which tests/Test-HookParity.ps1
# checks. Needs only sh, awk, sed, and find.
#
# Usage: pipe the hook's JSON input on stdin. An optional first argument names a rules file to read
# on its own, in place of the default resolution order.

set -u

# Without these the output is an empty context that still parses, so a missing tool would pass for a
# working hook. Exiting non-zero makes the tool report the hook as failed instead.
for required_tool in awk sed find head tr dirname cat wc; do
    if ! command -v "$required_tool" >/dev/null 2>&1; then
        echo "model-preflight: $required_tool not found on PATH" >&2
        exit 1
    fi
done

rules_arg=${1-}
plugin_root=$(CDPATH='' cd -- "$(dirname -- "$0")/.." && pwd)
nl='
'
tab=$(printf '\t')

# Extract one `- **Marker**: ...` bullet, joining wrapped continuation lines into one line. Matching
# is case-insensitive to agree with PowerShell's -match.
get_trigger_line() {
    awk -v marker="$2" '
        BEGIN { pattern = tolower("^[ \t]*-[ \t][*][*]" marker "[*][*]:") }
        { sub(/\r$/, "") }
        found == 0 && tolower($0) ~ pattern {
            text = $0
            sub(/^[ \t]*-[ \t]*/, "", text)
            found = 1
            next
        }
        found == 1 {
            if ($0 ~ /^[ \t]+[^ \t]/ && $0 !~ /^[ \t]*-[ \t]/) {
                line = $0
                gsub(/^[ \t]+|[ \t]+$/, "", line)
                text = text " " line
            }
            else {
                found = 2
            }
        }
        END { if (found) printf "%s", text }
    ' "$1"
}

# Return the body under a `## Heading` up to the next `##` heading or horizontal rule. A `###`
# subheading stays part of the body.
get_instruction_section() {
    awk -v heading="$2" '
        { sub(/\r$/, "") }
        state == 2 { next }
        state == 0 {
            if (tolower($0) ~ ("^##[ \t]+" tolower(heading) "[ \t]*$")) state = 1
            next
        }
        {
            if ($0 ~ /^##[ \t]/ || $0 ~ /^---[ \t]*$/) { state = 2; next }
            body = (count++ ? body "\n" : "") $0
        }
        END {
            if (state) {
                sub(/^[ \t\n]+/, "", body)
                sub(/[ \t\n]+$/, "", body)
                printf "%s", body
            }
        }
    ' "$1"
}

hook_input=$(cat)
session_settings=''
if command -v python3 >/dev/null 2>&1; then
    session_settings=$(printf '%s' "$hook_input" | python3 "$plugin_root/scripts/read-session-settings.py" 2>/dev/null) || session_settings=''
fi
if [ -z "$session_settings" ]; then
    session_settings='Current model: unknown (python3 is unavailable or failed to decode hook metadata).
Current reasoning effort: unknown (python3 is unavailable or failed to decode hook metadata).'
fi
session_id=$(
    printf '%s' "$hook_input" |
        sed -n 's/.*"session_id"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p' |
        head -n 1
)
if [ -n "$session_id" ]; then
    session_id=$(printf '%s' "$session_id" | tr -c 'A-Za-z0-9_-' '_')
else
    session_id=unknown
fi

# Keep counters in the user profile. The system temporary directory can be shared with other users.
state_dir="${HOME-}/.model-preflight"
turn=1
if [ -n "${HOME-}" ] && [ ! -L "$state_dir" ] && (umask 077; mkdir -p "$state_dir") 2>/dev/null; then
    counter_file="$state_dir/$session_id.count"
    if [ ! -L "$counter_file" ]; then
        if [ -f "$counter_file" ]; then
            last_turn=$(head -n 1 "$counter_file" 2>/dev/null)
            case $last_turn in
                '' | *[!0-9]*) turn=1 ;;
                *) turn=$((last_turn + 1)) ;;
            esac
        fi
        (umask 077; printf '%s\n' "$turn" >"$counter_file") 2>/dev/null || turn=1
    fi
    find "$state_dir" -name '*.count' -type f -mtime +7 -exec rm -f {} + 2>/dev/null
fi

if [ -n "$rules_arg" ]; then
    set -- "$rules_arg"
else
    set -- \
        "${MODEL_PREFLIGHT_RULES-}" \
        "$HOME/.agents/model-strategy.md" \
        "$HOME/.codex/AGENTS.md" \
        "$HOME/.claude/model-strategy.md" \
        "$plugin_root/skills/model-preflight/SKILL.md"
fi

candidate_list=''
escalate=''
downshift=''
recheck=''
tiers=''
pause=''
rules_source=''
for candidate in "$@"; do
    [ -n "$candidate" ] || continue
    candidate_list="${candidate_list:+$candidate_list, }$candidate"
    [ -z "$recheck" ] || continue
    [ -f "$candidate" ] && [ -r "$candidate" ] || continue
    if command -v cygpath >/dev/null 2>&1; then
        candidate_source=$(cygpath -am -- "$candidate") || continue
    else
        candidate_source=$(
            CDPATH='' cd -- "$(dirname -- "$candidate")" &&
                printf '%s/%s' "$PWD" "${candidate##*/}"
        ) || continue
    fi
    candidate_escalate=$(get_trigger_line "$candidate" 'Escalate')
    candidate_downshift=$(get_trigger_line "$candidate" 'Downshift')
    candidate_recheck=$(get_trigger_line "$candidate" 'Re-check')
    # All three or none, for the reason given at the same check in the PowerShell script.
    if [ -n "$candidate_escalate" ] && [ -n "$candidate_downshift" ] && [ -n "$candidate_recheck" ]; then
        escalate=$candidate_escalate
        downshift=$candidate_downshift
        recheck=$candidate_recheck
        tiers=$(get_instruction_section "$candidate" 'Tiers')
        pause=$(get_instruction_section "$candidate" 'Pause')
        rules_source=$candidate_source
    fi
done

missing_note=''
if [ -z "$recheck" ]; then
    missing_note="$nl${nl}NOTE: no complete model strategy could be read from $candidate_list. A rules file has to \
carry all three of the Escalate, Downshift and Re-check bullets, and one carrying only some of them \
is skipped. The preflight is running without its trigger list. Tell the user, so the rules file \
gets restored or MODEL_PREFLIGHT_RULES is pointed somewhere valid."
fi

if [ $((turn % 5)) -eq 1 ]; then
    context='Before starting a new task, apply the model strategy below before any skill announcement, plan, or
tool call. A new task starts when a message introduces a goal, file, or scope not already in play.
Before your first tool call on a new task, state the verdict in one sentence in your reply: the
setting you are keeping or recommending, the single trigger closest to the task, and why it does or
does not apply. Silence is not a verdict.'
    [ -z "$escalate" ] || context="$context$nl$nl$escalate"
    [ -z "$downshift" ] || context="$context$nl$nl$downshift"
    [ -z "$recheck" ] || context="$context$nl$nl$recheck"
    [ -z "$tiers" ] || context="$context$nl$nl## Tiers$nl$nl$tiers"
    [ -z "$pause" ] || context="$context$nl$nl## Pause$nl$nl$pause"
    context="$context$nl${nl}The check is not limited to the first action of a task. The Re-check bullet above names the moments
where a task has quietly become a different one. At each of them, run the check again and state the
verdict again, then follow the selected policy's decision.$missing_note"
else
    context='Model preflight: if this message starts a new task (a goal, file, or scope not already in play), or a
Re-check moment has occurred since the last verdict, state the verdict in one sentence in your reply:
the setting you are keeping or recommending, the closest trigger, and why it does or does not apply.
Silence is not a verdict.'
    [ -z "$recheck" ] || context="$context$nl$nl$recheck"
    context="$context$missing_note"
fi

# Threads and their coordinator both have this variable, so one note addresses both. It is observed
# in cloud sessions, not documented. Where it is absent, the policy's own Projects rule still applies.
if [ "${CLAUDE_CODE_PROJECTS_SESSION-}" = 1 ] && [ -n "$rules_source" ]; then
    [ $((turn % 5)) -eq 1 ] || exit 0
    project_note="Model preflight: this is a Claude Project session, so do not run the check, load its skill, state a
verdict, or pause for a model switch.
If you are a thread, work on the setting you were started with.
If you are the coordinator, the user wants you to choose the model and effort for every new thread.
Before starting one, read the Escalate and Downshift bullets and the ## Tiers section of
$rules_source once, then set both silently.
A model or effort the user names wins."
fi

context="$session_settings$nl${nl}Use these current settings when available. Never infer a picker setting from local defaults.
Follow the policy's stay, delegation approval, or session-switch decision before proceeding.
$nl$context"

[ -z "${project_note-}" ] || context=$project_note

context_bytes=$(printf '%s' "$context" | wc -c)
if [ "$context_bytes" -gt 2000 ]; then
    if [ -n "$rules_source" ]; then
        context="$session_settings$nl${nl}Model preflight: read the policy at $rules_source before choosing a model or starting work.
This policy read is the only bootstrap tool action allowed before the verdict.
Apply only its Escalate, Downshift, Re-check bullets and ## Tiers and ## Pause sections.
Then state the verdict and follow its stay, delegation approval, or session-switch decision.
Use current settings when known; never infer them from local defaults.
If the policy cannot be read, report that preflight could not load. Do not claim it ran."
    else
        context="$session_settings$nl${nl}NOTE: no complete model strategy could be read. Preflight could not load.
Restore the Escalate, Downshift and Re-check bullets or point MODEL_PREFLIGHT_RULES at valid rules."
    fi
    context_bytes=$(printf '%s' "$context" | wc -c)
    if [ "$context_bytes" -gt 2000 ]; then
        context="$session_settings$nl${nl}NOTE: selected policy path is too long for the hook context budget.
Preflight could not load; shorten the rules path."
    fi
fi

escaped=$(
    printf '%s' "$context" |
        sed -e 's/\\/\\\\/g' -e 's/"/\\"/g' -e "s/$tab/\\\\t/g" |
        awk 'NR > 1 { printf "%s", "\\n" } { printf "%s", $0 }'
)
printf '{"hookSpecificOutput":{"hookEventName":"UserPromptSubmit","additionalContext":"%s"}}\n' "$escaped"
