# Model Preflight

Requires the latest stable model version within the task's tier, checks effort before work
starts, and says out loud which setting it picked. An older version requires an explicit choice.

The problem it solves is quiet mismatch in both directions. A session chosen for routine edits
can reach an unresolved security or architecture decision. A session left on a top-tier
model answers a status question and spends the quota anyway. Neither announces itself, and a check
that happens silently in the model's head is indistinguishable from one that never happened.

So the check is visible. Outside a Claude Project, every new task gets one sentence naming the setting being kept or
recommended and the trigger closest to the task. Model freshness is resolved first. For a tier
or effort mismatch, the session checks whether an independent agent can do the task at the appropriate setting.
When that fits, it offers one agent and waits for approval. Work that needs the main session's
continuing judgment or interaction still gets a session-switch pause.

An agent offer names the model, effort, bounded task, and expected result. After approval, the
agent gets a short brief and returns its findings to the main session. Both stronger and cheaper
agents qualify, subject to the current runtime's tools, permissions, and model access. Delegation
consumes usage for the child and the handoff; a saving is not guaranteed.

For an Astra or top-tier recommendation, preflight briefly explains the benefit and expected allowance
impact. It reports remaining allowance only when the host or user supplies it. Where a viable
way to conserve usage exists, it offers one option with its scope or quality tradeoff. Choosing
that option explicitly approves the described path; a required picker change still uses the
switch handshake. The plugin does not calculate task prices or remaining subscription quota.

Downshift decisions distinguish changing models from changing effort within one model. Cache
reuse and conversation-processing costs depend on the provider and client. Preflight uses relevant
documentation or observed behavior where available and states uncertainty otherwise.

Re-check events reassess the remaining work. More files, another repository, user feedback, or
another review round does not automatically justify a stronger setting. A switch recommendation
must identify the actual reasoning problem or failure risk, explain why the lower setting is
insufficient, and state what the proposed model and effort pair adds.

Security escalation requires substantive judgment about exploitability, trust boundaries, or
access design. Routine error logging, documented API scope corrections, and established security
patterns use the ordinary tier unless they introduce that reasoning problem.

## Where it runs

The plugin carries the policy two ways: a `UserPromptSubmit` hook on hosts that can run it,
and a skill holding the same policy for other surfaces.

The policy has separate routes for Claude, OpenAI agent surfaces (Codex and ChatGPT Work), and
ordinary ChatGPT Chat. Work shares the agent tier mapping and uses its native GUI controls. Chat
uses only choices established in its own picker; it does not inherit Sol or Luna recommendations.
If a concrete Chat recommendation needs unknown picker details, preflight asks once and waits
before task work. Once a supported choice is known, the switch pause applies, including the usage
context and optional conservation path for a top-tier recommendation.

| Surface | Policy carrier | Delivery limits |
| :- | :- | :- |
| Claude Code | Plugin hook and skill | Hook needs the scripts and shell prerequisites in its execution environment |
| Claude Cowork | Plugin hook and skill | Hook needs those same prerequisites; use the skill where they are absent |
| Claude chat on web or Desktop | Plugin skill | Plugin hooks and subagents do not run in chat |
| Claude Project, local thread | Plugin hook and skill, as in Claude Code | Needs Claude Code v2.1.302 or later on that machine; the project variable the hook looks for is unverified here, so its reminder can still appear, and the policy tells the thread to skip the check |
| Claude Project, coordinator and cloud threads | Account-enabled plugin's hook and skill, or a repository `CLAUDE.md` | Local plugins and skills do not reach them; the hook sends the [project note](#in-a-claude-project) instead of the check |
| Local Codex CLI or desktop | Trusted plugin hook and skill | Both orchestration and execution must support local hooks |
| Local ChatGPT Work | Trusted plugin hook and skill | Requires local orchestration, available scripts, and shell prerequisites |
| Hosted or cloud-orchestrated Work | Plugin skill | Plugin command hooks do not run, even when tools execute locally |
| ChatGPT Chat | Plugin skill | Work/Codex command-hook assumptions do not apply |
| Codex IDE extension | Separately installed filesystem skill | Plugins are unsupported; marketplace installation does not install this fallback |

These are carrier capabilities, not a guarantee that the model follows the instructions. A skill
can be selected explicitly; automatic relevance selection can miss it. A hook can deliver context
that the model fails to apply. Provider references: [Claude plugins](https://support.claude.com/en/articles/13837440-use-plugins-in-claude),
[OpenAI plugin surfaces](https://learn.chatgpt.com/docs/plugins), and
[cloud hook limits](https://learn.chatgpt.com/docs/hooks).

In Claude chat and Cowork the pause names the native model menu and the effort or extended thinking
controls it exposes, since there is no `/model` command there. OpenAI GUI routes use their native
controls. The Codex app can combine models and preset efforts on one slider. Preflight recommends
the model and effort pair the task needs, using a matching preset when available or directing the
user to set both individually through manual or Advanced controls. A missing preset does not
establish that the pair is unavailable. Each route omits controls that the selected model fixes
or the surface does not support, including through manual controls.

The triggers cover everyday chat as well as code. Summaries, drafting, explanations, and everyday
advice stay on the default tier. Medical, legal, financial, or safety questions, research that has
to reconcile conflicting sources, and synthesis across long documents escalate. Quick facts and
reformatting suit the smallest model.

### In a Claude Project

The coordinator chooses each new thread's model and effort from the policy's tiers when it starts
the thread, and says nothing about it. Threads do not run the check, state a verdict, or pause. A
model or effort you name wins.

In cloud sessions the hook recognizes a project by `CLAUDE_CODE_PROJECTS_SESSION=1`. It then sends
a short note on the first turn and every fifth turn after, and nothing on the turns between. Claude
Code sets that variable but does not document it. If it goes away, the hook sends its normal
reminder again and the policy text still exempts project sessions.

A coordinator can treat setting a model as something to do only when you ask. The note and the
policy both say that you want it. Where neither reaches the coordinator, for example because the
plugin is not enabled on your account, add this to the project's instructions:

> Choose the model and effort for every new thread yourself, matched to its task, and set both when
> you start it. Don't explain the choice. A model or effort I name wins. Threads don't run model
> preflight, state a verdict, or pause for a model switch.

## Requirements

The hook runs on either of two runtimes and needs one of them:

- PowerShell 7 on PATH as `pwsh`, which it prefers.
- A POSIX `sh` with standard utilities including `awk`, `sed`, `find`, and `wc`, which it falls back
  to when `pwsh` is missing.
  Python 3 decodes picker metadata on this path; without it the policy still loads and reports
  the current settings as unknown. The PowerShell implementation needs no Python dependency.

The hook command is `pwsh ... || sh ...`, which parses the same in bash, PowerShell 7, and
`cmd.exe`, so it works whichever shell the tool launches hooks with. With neither runtime present,
the tool reports a failed hook command on every prompt. The skill needs nothing.

## Install

### Claude Code

```powershell
claude plugin marketplace add thisjustin816/model-preflight
claude plugin install model-preflight@thisjustin816
```

### Local Codex CLI or desktop

```powershell
codex plugin marketplace add https://github.com/thisjustin816/model-preflight
codex plugin add model-preflight@thisjustin816
```

The CLI also provides a `/plugins` browser. Start a new local session after installing or updating
so it loads the intended plugin version, then review and trust its hook where required.

To update, run `claude plugin update model-preflight@thisjustin816`, or re-run the Codex add
command, which replaces the installed copy in place.

### Claude chat and Cowork

Open Customize, then Plugins. Add this repository as a marketplace using
`https://github.com/thisjustin816/model-preflight`, and install Model Preflight from it. Account
plugins follow the signed-in account; supported Claude Code versions can sync them at startup.
API-key and cloud-provider sessions use their own installation path. Select the skill through
the `/` or `+` menu in chat or Cowork when you want to ensure it is loaded. See the
[Claude installation guide](https://support.claude.com/en/articles/13837440-use-plugins-in-claude)
for account, client-version, and organization restrictions.

### ChatGPT Chat and Work

Use the native Plugins tab to install an entry available to your account or workspace, start a
new chat, and select Model Preflight's skill with `@` or ask to use it. This repository's local
marketplace commands do not publish it to the universal directory or install it into a hosted
workspace. Repository-marketplace distribution varies by surface; use the source your workspace
or account exposes. See the [plugin installation guide](https://learn.chatgpt.com/docs/plugins)
and [packaging and distribution guide](https://developers.openai.com/plugins/build/plugins).

Web installation does not place shell scripts in an execution environment. Hosted Work uses the
skill for this plugin's preflight; a web install cannot enable its command hook. See the
[script deployment and trust requirements](https://developers.openai.com/plugins/build/plugins)
and [cloud-orchestration restrictions](https://learn.chatgpt.com/docs/hooks).

The IDE extension needs a separately installed filesystem skill to use this policy. Follow its
[skill discovery instructions](https://learn.chatgpt.com/docs/build-skills); plugin support
in the CLI or desktop app does not establish plugin support in the IDE.

## Releases

The Claude and Codex plugin manifests carry the same `MAJOR.MINOR.PATCH` version. Versions follow
[Semantic Versioning](https://semver.org/). A release is an annotated `vMAJOR.MINOR.PATCH` tag on
the tested `main` commit. Published tags do not
move.

For each release, update both manifests in the pull request and run
`python scripts/check_release_version.py` with the test suite. After the change reaches `main`,
tag that commit and push the tag:

```sh
git tag -a vX.Y.Z -m "Model Preflight X.Y.Z"
git push origin vX.Y.Z
```

Replace `X.Y.Z` with the version in the manifests. The tag is created only after the pull request
is merged, so it points to the commit users install.

The tag build checks that its name matches both manifests. Marketplace entries that pin a commit
can move to the tagged commit after its changes are reviewed.

## What it reads and writes

Every hook invocation includes a current-settings header, including the short reminder turns.
The hook accepts top-level `model` and `reasoning_effort` fields when the host supplies them.
Codex can also supply `transcript_path`, `session_id`, and `turn_id`. When effort is missing,
the reader can recover it from a Codex `turn_context` record only when the session ID and exact
turn ID match, and the recorded model agrees with any model supplied by the hook. It can also
recover a missing model while reading that matching record. It never takes an earlier turn's
setting or a local CLI default. Missing, unreadable, or unmatched metadata is reported as unknown.

Claude Code's `UserPromptSubmit` schema does not supply the same active model and effort fields.
Its model field belongs to `SessionStart`, while its effort object is documented for tool-context
events. This plugin does not track those events or reconstruct current Claude picker settings
from earlier session records. A Claude prompt can therefore load preflight successfully while
its header reports unknown model and effort. See the [Claude hook input contract](https://code.claude.com/docs/en/hooks).
On a surface that only loads the skill, no hook metadata header is produced. Unknown metadata
does not establish a mismatch or prove which models are selectable.

Only model and effort are injected; transcript messages and credentials are not printed. This
requires a host that actually runs the hook. Loading the policy through AGENTS.md alone cannot
produce picker metadata. A recommendation to change the main session's model or effort ends the
turn and waits for the user's `y` or an explicit choice of its offered conservation path. An
independent-agent offer waits for explicit approval unless delegation is already authorized.
Injection does not change the picker or spawn an agent.

The policy requires the latest stable version within the selected task tier. At the first
preflight in a session, the model checks current official provider guidance or authoritative
live host metadata, then reuses that evidence until a newer release or a changed access context.
When a source check is needed, it states the observed setting and the pending check before the
lookup, then gives its completed verdict before task work. If the source cannot be checked,
continuing with an unverified version requires the user's explicit choice.

The hook does not enumerate available models. Access is established separately by active-model
metadata or the user's confirmation from the current native picker. Unknown access prompts one
question and pauses work. Known access to a newer version requires the session-switch pause,
including for short tasks. An older version requires the user's explicit choice. A release,
configured default, or cached catalog does not establish access. Confirmation expires when the
account, workspace, provider, or surface changes, or access is lost. Subagent availability is
checked in its own runtime.

The hook makes no network calls and sends nothing anywhere. The model's version check can use
an official documentation lookup. On each prompt the hook:

- Reads current model metadata from hook input and, when necessary, only the matching turn's
  settings from the host-provided transcript.

- Reads the first rules file it finds in the order listed under
  [Changing what it recommends](#changing-what-it-recommends). That includes
  `$HOME/.codex/AGENTS.md`, which it uses only if that file carries all three marker bullets.
- Writes a one-line turn counter per session to `model-preflight/<session-id>.count` in the
  system temp directory, and deletes counters older than seven days. The counter drives the
  full-block and reminder cadence.
- Prints the injected text to stdout, where the tool reads it as additional context.

The skill is instructions only and runs nothing.

## How it differs from similar plugins

Several plugins route models from a `UserPromptSubmit` hook. The two nearest:

- [claude-model-router-hook](https://github.com/tzachbon/claude-model-router-hook) classifies
  prompts with regular expressions and warns, or optionally rewrites the model for the next
  session. It is Claude Code only and does not stop the turn.
- [model-picker](https://github.com/Tatendaz/model-picker) runs in both tools and suggests a model
  and effort, using a remote classifier that receives a snapshot of the prompt. It does not stop
  the turn either.

This plugin differs in three ways. The session model does the judging, against a policy you can
read and edit in markdown, so the hook sends no prompt text to a routing service. It states a
verdict on every new task, including when no switch is needed. Before a session switch it can
offer an independent agent, with approval. A session-switch recommendation ends the turn and
waits for your `y` or an explicit choice of an offered conservation path.

## What it injects

In a Claude Project the hook sends the note described [above](#in-a-claude-project). Everywhere
else, on the first turn of a session and every fifth turn after, the hook prepares the trigger list, tier
table, and pause format. Between those, it prepares a short reminder carrying the Re-check line.
Every message, including its metadata, is limited to 2,000 UTF-8 bytes to stay below host output
limits even for multibyte text.

When the prepared message exceeds that budget, the hook sends the selected policy's absolute path
and explicitly directs the model to read it before the verdict or other work. That policy read is
the only bootstrap exception to the rule requiring a verdict before tool calls. The model applies
only the three trigger bullets and the `## Tiers` and `## Pause` sections. If it cannot read the
file, it reports that preflight could not load. A path too long to fit produces a bounded failure
note; missing-policy diagnostics are also kept within the budget.

The cadence exists because the failure this guards against is not forgetting the rule at the start
of a session. It is a task growing into a different task around turn 12, long after the opening
instructions have scrolled out of attention. The reminder is small enough to repeat and carries the
part that matters mid-session.

## Changing what it recommends

To refresh recommendations from current model information, follow the
[model policy maintenance procedure](docs/model-policy-maintenance.md). Use it for each model
release or control change that could affect the policy, and when asked to review the latest
guidance. It covers both vendors, separates product availability from account access, and records
why each switching criterion changes or stays the same.

A weekly workflow, [model-releases.yml](.github/workflows/model-releases.yml), runs
`scripts/check_model_releases.py`. It compares the newest Claude and OpenAI versions on the
vendors' official pages with the versions the policy lists. A newer release, or a page it cannot
read, fails the run and opens an issue. That red run and issue are a record, not a notification,
and the script never edits the policy. The alert users see is in-session: when the policy's own
source check finds a release it has not reviewed, the verdict says so once per session and points
them to this repository.
The script only knows the family names the policy already lists, so a brand-new family name needs
a manual look at the vendors' release pages.

The policy lives in [skills/model-preflight/SKILL.md](skills/model-preflight/SKILL.md), which is
both the skill and the file the hook reads at runtime. Edit it and the next turn uses it. Nothing
needs rebuilding, and neither hook script holds a copy.

The tier table there is one person's mapping of task shapes to models. Yours will differ. Rewrite
the `## Tiers` section and leave the rest, or rewrite all of it.

For Claude, general coding and knowledge work starts on Opus 5.6 at medium. Clear, scoped work
and interactive chat use Sonnet 5.6 at medium. Haiku 5.5 uses low for trivial work and medium for
high-volume extraction or bounded reading. Substantive escalations use Opus high, then extra high
if a serious attempt falls short. The hardest decisions use Fable 5.2, starting at medium in
Claude Code and retaining high in chat and Cowork.
For security work at that level, Mythos 5.2 replaces Fable on accounts approved for it. It is the
same underlying model, so it is not a separate tier, and preflight never stops to ask about access.
Those are policy choices, not claims that every product has the same default. Thinking is fixed
on for the current models in Code and chat, so their pauses omit that control. See
[Claude model configuration](https://code.claude.com/docs/en/model-config) for provider guidance.

In Work and Codex, GPT-6.2 Sol, GPT-6.1 Terra, GPT-6 Luna, and GPT-6.3 Astra are the reviewed
versions. Preflight verifies freshness and access before task work. Access depends on the client,
plan, workspace permissions, and rollout progress, and Enterprise and Edu can require admin
enablement. Unknown access prompts one question; an unavailable current version requires an
explicit choice to continue on a named older version.

In Codex and Work, start substantive development on Astra medium. This includes choosing
implementation behavior, investigating bugs, reviewing correctness, and testing interactions.
Use Sol medium for predictable low-risk edits, routine configuration, documentation and general
non-code work. Terra medium covers read-heavy exploration and Luna high covers mechanical tasks.
Use Astra high for interacting systems that require deeper reasoning or a serious unresolved
failure. Extra high and max each need a specific justification.

This routing judgment gives more weight to development quality than the broad
[provider starting point](https://learn.chatgpt.com/docs/model-selection). Compare
[native coding agents](https://artificialanalysis.ai/agents/coding-agents/comparisons/claude-code-vs-codex/)
and [terminal tasks in a shared harness](https://www.vals.ai/benchmarks/terminal-bench-4-1)
within each evaluation. Neither measures a user's remaining allowance.

Older versions such as GPT-6.1 Sol and GPT-6.2 Astra require an explicit choice, even for a small task. The policy's starting efforts differ from some product defaults: new
Work chats use Sol light on supported consumer plans and medium in enabled Enterprise workspaces.
See the official [model guidance](https://learn.chatgpt.com/docs/models?surface=web)
and [task and effort examples](https://learn.chatgpt.com/docs/model-selection).
Use the effort levels supported by the current Work or Codex client's presets or manual controls;
API controls can differ. Recommendations are not limited to the pairs on the app's preset slider.

To drive the hook from a file of your own instead, set `MODEL_PREFLIGHT_RULES` to its path. The
full resolution order is:

1. `$MODEL_PREFLIGHT_RULES`
2. `$HOME/.agents/model-strategy.md`
3. `$HOME/.codex/AGENTS.md`
4. `$HOME/.claude/model-strategy.md`
5. the skill bundled with this plugin

The first file that actually carries all three marker bullets wins. A candidate carrying none of
them, or only some, is skipped rather than treated as a policy, so a global `AGENTS.md` written
for something else costs nothing. If you already keep model guidance in one of these, the plugin
picks it up with no configuration. The skill always carries the bundled policy, so on surfaces
where only the skill loads, your own file does not reach the session.

Three things in whatever file you point it at are a contract:

- The `## Tiers` heading.
- The `## Pause` heading.
- Bullets starting `- **Escalate**:`, `- **Downshift**:`, and `- **Re-check**:`.

Anything else in the file is ignored, which makes a wider instruction file usable as the source. A
file carrying the three bullets but no `## Tiers` section injects the triggers alone, and that is
the right result when your tier table already reaches the session another way, such as a global
instructions file the tool loads on its own.

Rename a heading and that section drops out. Reshape one of the three bullets and the file stops
qualifying at all, so the next candidate in the order is used instead. The hook appends a NOTE when
no candidate qualifies, so a rules file it cannot use reports itself rather than going quiet.

## Checking it works

Run the hook directly and read what it would inject:

```powershell
'{"session_id":"test"}' |
    pwsh -NoProfile -File ./scripts/Add-ModelPreflightContext.ps1 |
    ConvertFrom-Json |
    ForEach-Object { $_.hookSpecificOutput.additionalContext }
```

The POSIX port takes the same input, with the rules file as an optional first argument:

```sh
echo '{"session_id":"test"}' | sh ./scripts/add-model-preflight-context.sh
```

Point either at a rules file that does not exist to confirm the NOTE appears. A check that cannot
fail proves nothing when it passes.

`tests/Test-HookParity.ps1` runs both scripts against the same inputs and fails if their injected
text differs by a character. CI runs it on Linux, macOS, and Windows.

In a live session, look for a one-sentence verdict before task work, or the Chat route's picker
question when a concrete recommendation needs it. On hook-enabled surfaces, confirm in the host's
hook diagnostics that the enabled, trusted hook ran and delivered its context. An oversized policy
reference also requires the model to read the selected file before the verdict.

If context arrived but the model omitted preflight, delivery worked and compliance failed. If
the hook did not run, check registration, trust, execution support, and shell prerequisites. On
skill-only surfaces, select the skill explicitly and confirm it loaded. A visible verdict alone
does not prove a hook ran, and a missing verdict alone does not identify the failure.

## Codex caveats

On supported local Codex hosts, plugin hooks need trust for their current definition. After an
install or update, check registration and trust before relying on hook delivery. The skill can
still produce a verdict without the hook. See the [hook trust contract](https://developers.openai.com/plugins/build/plugins).

For a local Codex build confirmed to read only the global hooks file and ignore plugin hooks,
register the hook in `~/.codex/hooks.json` using the absolute path to the installed plugin:

```json
{
  "hooks": {
    "UserPromptSubmit": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "pwsh -NoProfile -File \"<plugin-path>/scripts/Add-ModelPreflightContext.ps1\" || sh \"<plugin-path>/scripts/add-model-preflight-context.sh\"",
            "statusMessage": "Checking model fit"
          }
        ]
      }
    ]
  }
}
```

Codex also renders injected context as a visible developer message in some versions, so the block
may appear in your transcript rather than staying in the background. It is noisy, not broken.
