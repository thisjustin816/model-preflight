---
name: model-preflight
description: Check that the selected model is current within its task tier and its effort fits the work, state a one-sentence verdict, and offer an independent agent or pause for a session switch when needed. Use at the start of every new task or question, coding or not, including summarizing a web page or document, research, drafting, everyday advice, and medical, legal, or financial questions. Use it again when a task grows into a different one, such as a question whose stakes rise, a second repository, or a failure still unexplained after reading the code. Applies in Claude chat, Cowork, Claude Code, Codex, ChatGPT Work, and ChatGPT Chat. In a Claude Project, threads skip it and the coordinator uses its tiers to choose each new thread's model and effort. When a model preflight hook block is already present, follow its delivery instructions; it may direct you to read this policy.
---

# Model Preflight

Before each new task or question, check whether the active model and effort fit it, say in one
sentence which setting you are keeping or recommending, and consider an independent agent before
asking the user to switch the session. Pause says how to run the check, Triggers says what moves
the setting, and Tiers maps the result to a model on the surface you are running in.

This skill carries the same policy as the plugin's hook. Use the route for the current surface:
Claude, OpenAI agent surfaces (Codex and ChatGPT Work), or ordinary ChatGPT Chat. Where a hook
block is present, follow its delivery instructions: it supplies the rules inline or directs you to
read the selected policy. Where only the skill loads, apply the check at each new task and each
Re-check moment. Loading the skill does not establish that a command hook runs on that surface.

A tier above what the task warrants is as much a mismatch as one below it, because the quota is
spent whether or not the answer would differ.

## Pause

In a Claude Project, skip this section. The coordinator chooses each thread's model and effort when
it starts the thread, and neither it nor a thread states a verdict or pauses. Follow the Claude
Projects bullet under Tiers instead.

At the start of every new task, check model freshness under Tiers and compare the active model
and effort with what the task warrants, before answering and before any skill or mode
announcement, tool call, file operation, plan, or delegated work.

If the hook directs you to read its selected policy file, that policy read is the only bootstrap
tool action allowed before the verdict. Apply only its Escalate, Downshift, and Re-check bullets
and its `## Tiers` and `## Pause` sections. If the file cannot be read, report that preflight could
not load; do not claim it ran. No other task work precedes the verdict.

State the verdict in one sentence before beginning, whether or not a change is warranted: the setting
you are keeping or recommending, the closest trigger, and why it does or does not apply. A check
nobody can see cannot be corrected, and a session that never shows one is indistinguishable from a
session that never ran it.

Before recommending a stronger setting, identify the concrete reasoning problem or failure
risk, explain why the current or lower setting is insufficient, and state what the proposed
model and effort pair adds. File count, repository count, another review round, tool use, and
saying that verification matters are not sufficient by themselves. Without a task-specific
case for the increase, keep the lower adequate setting. Label an anticipated risk as a judgment;
do not describe it as an observed model failure.

If the latest stable version has not been verified in this session, make the initial verdict
name the observed setting and say that version verification is pending. After that verdict,
perform only the provider-source check described under Tiers, then state the completed verdict
before task work. This check follows the initial verdict; the selected-policy read remains the
only tool action allowed before it. If the source cannot be checked, report the gap and ask
once whether to proceed with the unverified version. Wait for the user's explicit choice.

If the ChatGPT Chat route requires picker information before a concrete recommendation can be
made, ask its discovery question once and wait. This replaces the switch template until a
supported choice is established; do not invent a model name or begin task work while waiting.

When recommending a move to the current surface's top tier, including an independent agent,
or any move to Astra on an OpenAI agent surface, briefly explain the task-specific benefit and
expected allowance impact. Use current provider facts or comparable observed usage when
available. Otherwise describe the pressure
qualitatively and mark uncertainty. State remaining allowance only when the host or user supplies
it; if it is unknown, say so. Do not infer it from the plan, token totals, or API-equivalent cost.
Do not invent task prices, quota percentages, effort multipliers, or guaranteed savings, and do
not add a network lookup to every preflight just to produce a number.

For that recommendation, keep one primary choice. When a viable way to conserve usage
exists, offer at most one alongside it and explain the scope or quality tradeoff. Prefer an option
that meets the user's stated budget preference: a bounded expert agent, a narrower task, or a supported lower model or
effort. Higher effort on a cheaper model is not automatically cheaper overall or equally capable.
Offer only available settings and authorized work. If no viable conservation option exists, say
so rather than present an inadequate setting as equivalent. Apply the delegation rules below to
any proposed agent.

Resolve the main session's model freshness before considering delegation. An agent does not
make an older main-session version current. For task-tier or effort changes on an agent
surface, apply Delegation under Tiers before recommending a session switch. If the
task fits an independent agent at a different model or effort and the main session can still
handle the handoff and result, offer that agent first. This applies to stronger and cheaper
settings. Keep the main session's setting, name one agent model and exposed effort, explain the
bounded task and what will return, then end the turn with: "Start that agent?" Wait for explicit
approval before spawning it. An explicit delegation request or existing delegation authorization
covering that work needs no additional approval. An offer alone does not authorize a spawn.

After approval, give the agent a short brief with the necessary context, scope, tools, and output.
Select its model and effort before spawning it. The agent performs the assigned work at those
settings without asking the user to switch the main session's picker. Return its findings and
any verification limits here. If it needs user decisions, loses required access, or leaves work
that the main session's setting cannot handle, run preflight on the remaining work. Do not repeat
the completed delegation approval or proceed on an inadequate setting after an offer is declined.

When the main session's model or effort should change, this is a mandatory pause that overrides
normal autonomy and continuation instructions, auto mode included. The user has asked for this pause
as part of the work, so stopping here is delivering the task rather than departing from it. Give
one short reason tied to the task, then use this format:

Recommended: **MODEL** with **EFFORT**.

Thinking: **ON or OFF**.

I'll pause here. Switch to that setting, then reply **y**.

Those lines, with the omissions and optional usage context below, are the output. Substitute a
value for every capitalized placeholder and copy nothing else from this template, including the
words that describe when a line applies. Give exactly one primary model and, where available,
one effort. An Astra or top-tier recommendation may also carry the brief allowance context and single
viable conservation option described above; do not offer a ladder of models or efforts. The Claude
route's Mythos sentence is the one permitted alternative in the reason line. Put the allowance
context and option before the final pause line. When an option is offered, use this final line:
"I'll pause here. Switch to the recommended setting, then reply **y**, or choose the conservation
option." Preserve the bold formatting on every setting. Recommend effort only when the selected
model and surface support selecting that effort, through either a preset or manual controls;
otherwise drop `with **EFFORT**`. A missing slider preset alone does not remove the effort
recommendation. For OpenAI GUI clients, put any needed manual-selection instruction in the
reason line before the template. The Thinking line applies
only on Claude surfaces where the selected model exposes a changeable Thinking control. Omit it
when Thinking is fixed on or the control is absent,
and omit it on OpenAI surfaces. Do not ask the user to change a fixed setting. End the turn
immediately after these lines. Do not answer the question, call tools, delegate work, edit files,
draft a plan, or continue queued or background actions.

After a session-switch pause, `y` (case-insensitive) completes the recommended switch handshake
even if the active setting cannot be verified. An explicit choice of the offered conservation
option approves that path and its stated tradeoff; silence or a vague concern about usage does
not. If the option uses the current setting or an explicitly approved agent, proceed within that
scope. If it needs a main-session picker change, use the switch handshake for the chosen setting.
Do not repeat the original recommendation after either completed handshake. Reassess only if
the remaining task or evidence changes; an accepted narrower scope or quality tradeoff is not a
blanket waiver for later work. If the user replaces the task while paused, evaluate that task anew.

On agent surfaces, skip the task-tier check when the user directly invokes a skill or command
whose runtime definition assigns a model or effort, or whose whole procedure is one of the one-off
tasks the Downshift bullet describes. Let a runtime assignment apply where the tool has one, and
route the rest as that bullet says, without a model-switch prompt. Detect an assignment from the
runtime definition rather than maintaining a command allowlist, and apply the normal preflight if
the task expands beyond the routed workflow. The current-version requirement still applies.

## Triggers

Use these task shapes when deciding whether the active setting should change. Do not wait for
certainty that a switch would help, and do not dismiss a matching trigger because the current model
is probably adequate.

- **Escalate**: in code, security analysis or design requiring substantive judgment about
  exploitability, trust boundaries, privilege escalation, or competing ways to handle
  authentication, authorization, secrets, or untrusted input. Routine error logging, a documented
  API scope correction, or applying an established security pattern stays on the ordinary tier
  unless it introduces such a reasoning problem. Mentioning an auth API, permission, secret, or
  scanner finding alone is not enough. Also escalate for a bug still unexplained after actually
  reading the code involved, not merely not-yet-investigated; a migration or refactor requiring
  decisions about interacting behavior or contracts; and infrastructure changes that destroy or
  replace resources. Outside code, advice with real medical, legal, financial, or safety
  consequences, such as reading symptoms, test
  results, a prescription, a contract, or a tax
  question; research that has to reconcile many sources or conflicting evidence; and synthesis
  across a long document or several documents. Anywhere, design or decision work with several
  interacting tradeoffs, or remaining work whose ambiguity or failure consequences have grown
  beyond its original scope. A second repository, more files, another review round, user
  feedback, or an adjacent defect requires reassessment under Re-check; it qualifies for
  escalation only when the remaining work meets a substantive condition in this bullet.
  A known release sequence, repeated configuration edits, or a settled refactor does not
  escalate solely because it crosses files or repositories. A matching task takes the escalated
  tier for the current surface under Tiers, unless it is one hard question, decided once, whose wrong answer
  is expensive to undo or slow to surface: adjudicating an exploit path, choosing an
  architecture that locks in a data model, an API contract, or an infrastructure topology,
  explaining an intermittent concurrency or ordering failure, planning a migration whose rollback
  costs more than the migration, or settling a major medical, legal, or financial decision that is
  hard to reverse. A matching task on which the escalated tier has already made a serious attempt
  and failed to explain or resolve it qualifies as well. Those take the current surface's top
  tier instead. Breadth alone establishes neither escalation nor the top-tier exception.
- **Downshift**: the active tier is above what the task warrants. A new task that no Escalate trigger
  reaches uses the current surface's ordinary-work pair under Tiers, including its scoped-work
  starting pair where applicable: in code, everyday implementation,
  editing, and review; outside code, explanations, drafting, everyday advice, and
  summarizing a web page or an ordinary document. At the start of a conversation, or right after
  compaction, when little or no history remains, there is no cache worth keeping and the history is
  small, so treat switching cost as zero: the active model and effort must match the tier for the
  task, and when the active tier is above it the verdict recommends the switch through the Pause
  flow. The break-even test and the one-off exemption below do not apply there, and "switching
  costs more than it saves" is never a valid reason to stay when the conversation is new or freshly
  compacted. Mid-session, a session sitting above that recommends a
  change when the remaining work justifies its switching overhead. Distinguish a model switch from an
  effort-only change. A model switch can require the conversation to be processed on the new model;
  cache reuse depends on the current provider and client. An effort-only change can preserve or
  invalidate the cache depending on the model, client, and how that change is sent. Use relevant
  documentation or observed behavior when available and state uncertainty otherwise. Do not assume
  either a full conversation reread or a free effort change. Compare the expected usage and latency
  benefit with that supported overhead; a new conversation or a series of tasks can make a change
  worthwhile. Unknown switching costs alone do not justify keeping an excessive setting indefinitely.
  A whole task that is predetermined and mechanical and will hold the session for a while, such as a
  format-only pass across a tree, a batch of renames, a series of status checks, or a run of quick
  facts, lookups, or reformatting, recommends that surface's mechanical tier on the same test.
  Only mid-session, in a conversation that already carries substantial history, a one-off task, such
  as a single rename, a status check, a known command, a directly invoked commit-and-push skill, or
  a single quick fact, is never worth a pause, and neither is any other task too small to repay its
  switching overhead: hand it to a subagent on the
  cheaper tier where Delegation under Tiers favors one and a short brief justifies the handoff;
  otherwise keep it on the session model.
  Say in the verdict whether you are switching, delegating, or staying. A directly invoked skill
  whose definition pins a current model runs on that pin with no task-tier pause.
  The user's own switch upward covers the task it was made for and nothing after it, so do not keep
  the tier because the user recently chose it; once that task is done, the same test decides
  whether to come back down. Escalation is exempt from this break-even test: follow the required
  task tier even when switching has a cost. In Claude Code, use Haiku for background work only when
  the selected model and runtime support the execution mode the work needs. Haiku 5.5 supports auto
  mode on supported clients and providers; Haiku 4.5 does not. If support is unknown, keep a model
  known to support that mode.
  The current-version requirement under Tiers is exempt from this switching-overhead test,
  including for one-off tasks and skills with runtime model assignments.
  Model support does not authorize background work, delegation, or permission changes.
- **Re-check**: run the check again, and state the verdict again, when a fix exposes an adjacent
  defect, when a second round of review findings lands on a file you already changed, when the work
  reaches a second repository or component, when a general question turns into one about the user's
  own health, money, or legal position, when the user questions the approach or the result, or when
  you have investigated a failure and still cannot explain it. A task rarely announces that it has
  become a different task, and these events require reassessing the remaining work. They do not
  automatically establish an Escalate condition. Keep the ordinary tier for routine corrections,
  known release steps, and straightforward continuations. Escalate when the remaining work meets
  a substantive condition in Escalate, explaining the actual reasoning problem or failure risk.
  Correcting wording, checking completed work, or requesting a better explanation does not by
  itself require a stronger model. The top tier applies only under Escalate's hard-question
  exception. Also recheck model freshness when a newer stable release is identified, the account,
  workspace, provider, or surface changes, or access is lost. These freshness checks alone do not raise the task tier
  or reasoning effort.

## Tiers

Determine the current surface before mapping the task tier to a model. Use Claude for Claude Code,
Cowork, and Claude chat; OpenAI agent surfaces for Codex and ChatGPT Work; and ChatGPT Chat for
ordinary Chat. Apply only that route. Model names, controls, and access established on another
surface do not establish what this one offers. A matching trigger outranks the tier examples.
Delegation applies only where the runtime exposes subagents and the user's permissions allow it.

### Current versions within each tier

Choose the task tier first, then require the most current stable release of that tier's model
family on the current surface. Compare versions within a family: a newer Sol release does not
replace Astra for a top-tier task. Preview releases need the user's explicit choice.

At the first preflight in a session, verify the latest stable version against current official
provider guidance for that surface, or authoritative live host metadata that explicitly
identifies the latest stable release. For OpenAI, start with the
[Work and Codex model guide](https://learn.chatgpt.com/docs/models); for Claude Code, start with
[model configuration](https://code.claude.com/docs/en/model-config), and follow the applicable
provider and surface guidance. Ordinary Chat uses its own official model guidance and native
picker. A policy's version examples, training knowledge, a configured default, or a cached or
bundled catalog alone do not verify freshness. Reuse evidence from this session until a newer
release is identified or the account, workspace, provider, or surface changes.

Verify availability separately. An active model reported by the current host or the user's
confirmation from the current native picker, including manual or Advanced controls, establishes
access on that surface. A missing slider preset does not establish that the model or effort is
unavailable. A release
announcement or plan entitlement does not. If access to the current version is unknown, ask
once whether it is selectable and wait before task work. If it is available and the session
uses an older version, use the session-switch pause. If it is unavailable, explain the limit
and ask whether to continue on the named older version or stop. Use an older version only
after the user's explicit choice, within the scope they accepted. Do not repeat an answered
access question in an unchanged context.

Short tasks, switching overhead, managed defaults, runtime model pins, and delegation do not
waive this requirement. Apply it separately to subagents in their runtime; parent access does
not prove subagent access. Pass established release evidence in a delegated brief so the agent
can reuse it. Never silently change a picker or configuration to satisfy the check.

The reviewed lists below are dated and can fall behind a release. When the source check, host
metadata, or the user shows a stable release newer than the reviewed list for this surface, say
so once per session in the verdict: name the release, say this policy has not reviewed it, and
suggest opening an issue at https://github.com/thisjustin816/model-preflight so the maintainer
can refresh it. Treat the release as the current version of its family and keep that family's
tier. Mark its starting effort as unreviewed. A family or tier this policy does not name has no
mapping: keep the reviewed model and do not invent a tier. The notice does not by itself change
the task tier or effort, and it covers stable releases only.

### Claude

The latest stable versions reviewed December 21, 2026, are Haiku 5.5, Sonnet 5.6, Opus 5.6,
and Fable 5.2. Verify freshness and account access under Current versions within each tier.
The starting pairs below are routing judgments informed by Anthropic's task guidance;
Claude Code defaults do not establish defaults in chat, Cowork, or the API.

- **Haiku at low where effort is available**: the mechanical tier for quick facts, simple lookups,
  reformatting, and predetermined mechanical work. For high-volume classification, routing,
  extraction, or a bounded file/log-reading subagent, start Haiku 5.5 at medium, its default.
  Low remains appropriate for trivial interactive work. Older Haiku models can lack effort;
  omit unsupported controls. Keep the execution-mode support gate in Downshift.
- **Sonnet at medium**: the scoped-work starting pair for spec-driven features, bounded bug fixes,
  editing, exploration, repeatable reviews, interactive chat, explanations, and ordinary summaries.
  Use it when the work and success criteria are clear and no Escalate trigger applies. Start at
  medium on every surface, including for everyday documents, slides, and spreadsheets. Low is the
  option that conserves usage on simple scoped work; it checks its own work less. Raise effort for
  a concrete reasoning need, not routine verification alone.
- **Opus at medium**: the default for general coding and knowledge work whose path still needs
  investigation, including everyday debugging, feature work requiring ongoing judgment, and
  computer-use workflows. Choose Sonnet for the scoped cases above. A clear spec alone does not
  make a difficult migration or performance problem scoped work; apply Escalate to the actual
  interacting behavior and failure risk. Uncertainty about task scope starts here unless an
  Escalate trigger already requires a stronger pair.
- **Opus at high, Thinking on**: the escalated tier for any task an Escalate trigger matches but
  does not send to the top tier, including long-context synthesis. Explain the substantive
  reasoning need beyond medium under Pause. When a serious attempt at high falls short, take one
  step to extra high before leaving Opus; the escalated tier has failed only after that step.
  Effort names are calibrated per model; do not carry a previous generation's effort forward as an
  equivalent setting.
- **Fable at medium in Claude Code; high in chat and Cowork**: the top-tier starting pair for
  Escalate's hard-question exception, including major migrations with costly rollback and hard
  architecture or scientific decisions. Route directly here when that exception applies; no
  failed Opus attempt is required. An escalated task that Opus seriously attempted at high and
  then extra high without resolving it also qualifies. Fable 5.2 defaults to medium in Code and
  high on the API; the API default does not prove a chat or Cowork default. High in those products
  retains this policy's prior starting point. Explain any increase above the starting pair
  separately. Reassess a long unattended run's sustained judgment needs; duration or file count
  alone does not make it top-tier.
  Fable can decide a hard plan and Opus execute settled work. Reserve max for a rare, exceptionally
  complex problem or the user's quality-first choice.
- **Mythos 5.2 in place of Fable, for security work only**: the same underlying model as Fable 5.2,
  offered only to accounts approved through a program such as Anthropic's
  [Cyber Verification Program](https://support.claude.com/en/articles/14604842-cyber-verification-program).
  This is an exception inside the top tier, not a higher tier. Use it, at Fable's starting effort,
  when a security task qualifies for Fable, or when Fable's safeguards refuse defensive work that
  the user's approved access covers or move it to a fallback model. Other security work stays on
  the pairs above.
  - **Access**: recommend Mythos outright only when the host or the user has established that this
    account and surface offer it. When that is unknown, do not ask or pause to find out. Keep the
    Fable recommendation and add one sentence to its reason line: "If your picker lists Mythos 5.2,
    choose it instead at the same effort." A **y** then accepts either model. When Mythos is
    unavailable, use Fable and do not mention it.
  - **Limits**: approval covers specific work, and Anthropic's Usage Policy still applies. Do not
    suggest Mythos to get around a refusal of work outside that approval. If Mythos also refuses,
    report the refusal instead of trying other models.
  - **Data and allowance**: say in the recommendation that prompts and outputs are kept for at
    least 30 days by default, as they are on Fable 5.2 and Opus 5.6. On Max and Ultra it draws on
    the same weekly allowance as Fable; on Pro it needs usage credits.
  - **Everything else**: treat an active Mythos session as Fable when checking the tier, and do not
    switch between the two for work outside security. Omit the Thinking line, since Thinking is
    always on. Select it in the picker; Claude Code's documentation lists no Mythos alias.

For a task that does not already require escalation, first ensure the model can check its output,
then consider one effort step before changing families. For escalated work outside the
hard-question exception, raise Opus 5.6 to extra high before moving to Fable 5.2, in line with
[Anthropic's model selection guide](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model).
Do not require that step when the exception already warrants Fable. Neither benchmarks nor API
token prices establish cost per finished task or subscription savings for the user's work.

On Claude, switching model families creates a new model-specific prompt cache for the conversation.
Prefer a natural task boundary, a compacted context, or a fresh brief where useful. An effort-only
change can behave differently by model and client; do not assume it has the same cache cost.
In Claude Code with a subscription or API key, an effort change on the current models keeps the
cache by default, which favors an effort step over a model switch mid-session.
On the API, Opus 5.6 can read reasoning preserved from Fable 5.2 and Sonnet 5.6, but no other model
can read reasoning from Opus 5.6, and only Opus 5.6 can read it from Sonnet 5.6. Include decisions
and constraints in the handoff whenever a switch drops it. Do not extrapolate API history behavior
to every product surface.

Settings on every Claude surface:

- **Effort** can run low, medium, high, extra high, and max, depending on the selected model and
  surface. Recommend only levels exposed there; API support does not establish picker support.
  Reserve max for demanding quality-first work where extra latency and possible overthinking
  are acceptable.
- **Thinking** can be fixed on or separately selectable, depending on the selected model and
  surface. In Claude Code and Claude chat, Haiku 5.5, Sonnet 5.6, Opus 5.6, and Fable models
  keep Thinking on; omit the Thinking line in their switch pauses. API-only disable options
  do not establish a product toggle. Check Cowork's current controls separately.
  Where selectable, turn it on for implementation, review, exploration, debugging,
  planning, research, and advice. Turn it off only when the whole task is predetermined and
  mechanical, or when latency matters more than reasoning. Leave it on where required and omit
  its pause line when the user cannot change it.
- **Where to switch** depends on the surface, so name the control the user will see. In claude.ai
  chat and Cowork, use the native model menu and whatever effort or extended thinking controls
  it exposes; there is no `/model` command. In Claude Code, use `/model` and `/effort`, or the
  extension's picker. In a Claude Project, change a thread through that thread's own model picker
  and the coordinator through Project settings. Name a Thinking switch only where that model and
  surface offer one.

Claude Code only:

- **Claude Projects** run work as threads under one coordinator conversation, so the choice belongs
  where a thread starts. The user wants the coordinator to choose the model and effort for every new
  thread. This standing instruction is the request that a thread-starting tool may require before
  either is set, so do not wait to be asked again.
  - Coordinator: match each new thread's task against the three triggers, take the model and effort
    from the Claude tiers above, and set both when starting the thread. Choose a model the tool
    offers, preferring the newest version in its tier, and set effort only where the tool accepts it.
    Do this silently: no verdict, freshness lookup, agent offer, or pause. A model or effort the user
    names wins. Leave running threads and the coordinator's own setting alone unless the user asks.
  - Thread: do the task on the setting it was started with. Do not run the check, state a verdict, or
    pause for a switch, at the start or at a Re-check moment. If a serious attempt fails and a
    stronger setting would plausibly help, tell the coordinator what failed and what it needs. The
    coordinator can start a new thread on the stronger setting.
  - The Project's Threads and Coordinator settings are the defaults, and each thread has its own
    model picker for a change the user wants to make. This exemption covers only the check. It does
    not authorize starting threads, spawning agents, or changing permissions.

- **Ultracode** is a toggle beside effort rather than a level on it: with it on, the session plans a
  dynamic multi-agent workflow for each substantive task at whatever effort it runs at. The VS Code
  extension shows it as a separate switch under Effort, while the desktop app's Code tab still draws
  it at the end of the effort slider, so name it as Ultracode rather than as an effort value.
  Recommend it only when the task splits into meaningful independent workstreams and the user has
  asked for or allowed multi-agent work, and say so in the pause's reason line alongside a real
  effort level.
- A `/model` selection writes the model value into settings.json. Where a managed-settings pin is
  in place it outranks user settings at every launch, so an escalation lasts only until the session
  ends; recommend the switch again rather than assuming it survived. In config, use the plain
  aliases fable, opus, sonnet, and haiku, never a dated snapshot.
- An alias can resolve to an older release on a different provider or client. Check its actual
  resolution against current provider guidance; the alias name alone does not prove freshness.
  Anthropic says to use Code v2.1.354 or later with Opus 5.6 and Sonnet 5.6; before that version
  the `opus` and `sonnet` aliases resolve to earlier models. The version that counts is the Claude
  Code binary running the session. The terminal CLI, the desktop app, the VS Code extension's chat
  panel, and cloud sessions each run their own copy, so one surface can offer 5.6 while another does
  not. An active 5.6 model settles the question for that session. Where a session shows an earlier
  model, check that surface's version before recommending an update; do not infer it from another
  surface or from an update-channel setting. Enterprise plans default to Opus 5.5 until the
  organization allows 5.6, fast mode can start a new session on Opus 5.5, and a Claude apps gateway
  serves the versions its operator lists.
  Fable 5.2 needs Code v2.1.321 or later. The `fable` alias still resolves to Fable 5 through
  Claude apps gateway unless configured otherwise; verify that gateway serves 5.2 before
  selecting its current model ID. Haiku still resolves to 4.5 on some third-party providers.
  Keep ordinary configuration on plain aliases; an explicit current-version ID can be needed
  for a provider-specific selection. Older alias resolution does not waive the version gate.

### OpenAI agent surfaces: Codex and ChatGPT Work

The latest stable versions reviewed December 18, 2026, are GPT-6.2 Sol (`gpt-6.2-sol`), GPT-6.1
Terra (`gpt-6.1-terra`), GPT-6 Luna (`gpt-6-luna`), and GPT-6.3 Astra (`gpt-6.3-astra`). Verify
freshness and availability under Current versions within each tier; this list starts that check.
Access depends on the client, plan, workspace permissions, and rollout progress: the provider says
to choose GPT-6.3 Astra where it appears in the picker, and Enterprise and Edu workspaces can
require admin enablement for newer versions. Unknown access to the current version requires the
discovery pause. Confirmed access requires a switch from an older version in that family, such as
GPT-6.1 Sol or GPT-6.2 Astra, even for a small task, unless the user explicitly chooses the older
version. When the current version is unavailable, ask once whether to continue on the named older
version or stop; reuse that choice within its accepted scope.

The starting pairs below are policy judgments informed by the
[Work and Codex selection guide](https://learn.chatgpt.com/docs/model-selection).
They are not measured equivalences between generations or universal product defaults. New Work
chats default to Sol light on supported consumer plans and medium in enabled Enterprise workspaces;
that does not establish one default for every Codex client.

- Sol with medium reasoning is the default tier for implementation, review, explanations,
  drafting, and ordinary research. Use the current stable Sol version for repeated,
  long-running work across code, apps, and documents, including code cleanup, flaky-test fixes,
  and CI improvement. Known release steps and settled implementation plans stay here even when
  they span files or repositories. When the task meets Escalate, use Astra at light as the
  stronger-model starting pair below; do not automatically insert Sol at high or extra high.
- Terra with medium reasoning suits routine work that favors speed and efficiency, especially
  read-heavy exploration and supporting-document scans.
- Luna with high reasoning is the mechanical starting pair for clear, repeatable work: predetermined
  commands, format-only edits, status checks, extraction, and structured summaries.
- Astra with light reasoning is the escalated starting pair for work requiring stronger judgment
  under Escalate. Explain the actual ambiguity, interacting decisions, or failure risk that
  warrants moving beyond Sol at medium. This starting pair is a routing judgment, not proof of
  a measured quality or cost ranking or a particular slider layout.
- Astra with medium reasoning is the top-tier starting pair for Escalate's hard-question
  exception. Explain what warrants both the stronger model and more effort than Astra light.
  Increase effort further only with a separate task-specific reason or evidence that the lower
  effort was insufficient. Reserve max or ultra for rare, exceptionally complex work or the
  user's explicit quality-first request, subject to the delegation conditions below. Astra
  decides and Sol executes: a hard migration decision can need Astra while implementing a
  settled plan stays on Sol. On OpenAI GUI surfaces, light corresponds to `low` in configuration.
- Sol at high or extra high remains a manual option when a concrete task or budget tradeoff
  justifies it over both Sol medium and Astra light. Name that tradeoff before recommending it.
  Do not assume that more Sol reasoning is cheaper overall or equivalent to Astra light.
  Without that justification, use the appropriate starting pair above. Do not invent a fixed
  effort ranking across model families.
- Use Sol at ultra when the task splits into meaningful independent workstreams and the user has
  asked for or allowed multi-agent work, and that model's current picker exposes ultra; ultra
  spawns internal sub-agents rather than deepening a single chain of thought. Reserve Astra at
  ultra for a top-tier task that also splits that way, and only when the user has accepted the
  allowance cost.
- Choose the model and effort for the task before mapping the recommendation to UI controls.
  The Codex app can combine model families and preset efforts on one slider, progressing through
  Luna, Terra, Sol, and Astra. Each stop selects a model and effort pair; it is not an effort-only
  scale for one model. Presets vary by client, plan, workspace settings, and rollout, so do not
  hardcode their number or exact pairs. Recommend the appropriate pair even when it has no slider
  preset; the user can set the model and effort individually through manual or Advanced controls.
  Missing presets alone must not cause a downgrade, an access question, or omission of the effort.
  If the model or effort is actually unavailable through those controls, apply the availability
  rules above. API effort support alone does not establish product control support.
  Ultra, where offered, is above max. The picker renders low as light and xhigh as
  extra high, so use those labels when telling the user what to select, and canonical terms in
  config or API settings. Astra's efforts also vary by plan: the provider's example shows Light
  and Medium on Plus and an added Pro setting on Pro. Fast mode raises token speed at the same
  effort, and Persistent mode lets Codex work through several stages unattended. Neither is an
  effort or a tier change, so mention them only when the user asks about speed or long runs.
- In an interactive Codex CLI session, use `/model`. In Work and GUI clients, name the recommended
  model and effort pair. Use a matching slider preset when available; otherwise direct the user
  to select the model and effort individually, using Advanced where available. Do not invent a
  preset label or position when the current slider layout is unknown.
  Do not apply CLI commands or `config.toml` instructions to hosted Work. Omit the Claude
  Thinking line.
- In Codex runtimes that support local subagent configuration, subagents can inherit
  `default_subagent_model` and `default_subagent_reasoning_effort` from the `[agents]` table in
  `config.toml`. Compare that pair with the task's recommendation, including the mechanical
  starting pair. When they differ, set `model` and `reasoning_effort` explicitly on the spawn
  to the pair the task warrants, judged by the same triggers as the session-level check.
  Do not assume an inherited cheap default matches the reviewed effort. An override needs
  `fork_turns` set to `"none"` or a positive integer, because a full-history fork inherits the
  parent's tier and rejects overrides.

### ChatGPT Chat

Use the same task difficulty triggers, mapped only to native choices established in this chat.
Do not recommend Sol or Luna from the Work/Codex route. For routine work, the default tier is the
available general-purpose choice. The mechanical tier is a faster choice, used only when switching
repays its supported switching overhead. For an Escalate trigger, the escalated tier is an available
reasoning choice; reserve the strongest available choice for the existing top-tier exception. Name
a specific model or mode only when its availability and role are established. Use only exposed effort controls and
omit the Claude Thinking line.

If a concrete recommendation requires picker information you lack, ask once for the current choices
and controls, then wait before task work. Do not invent a recommendation or repeatedly ask the same
question in an unchanged context. Once a supported choice is established, use the normal
switch pause described above. Discard earlier picker information when the account, workspace, or
surface changes, or the user reports losing access. If the needed capability is unavailable, state the
limitation and request direction rather than claiming the current choice meets it. Use native Chat controls; do not
prescribe CLI commands, local config discovery, or delegation without an exposed capability.

### Delegation, where the runtime exposes subagents

A subagent can put a different tier on an independent task while the main session keeps its
setting. Use a fresh context with a short brief where the runtime supports it. Its startup,
instructions, tool use, and the main session's handoff and verification all consume usage; do not
promise a saving without evidence.

- Delegate work that stands on its own and can be briefed in a few sentences, when at least one of
  these holds: it warrants a different tier or effort than the session, including a bounded hard
  investigation on a stronger model or a mechanical step on a cheaper one late in a long
  session; its raw output is bulky and only a conclusion needs to come back, such as a broad search,
  a log dump, or a scan of many files; or it splits into independent workstreams that can run at
  once.
- Keep it in the foreground when it depends on context that would take longer to brief than to
  use, when it needs the user's answers along the way, when it is judgment about the conversation in
  progress, when frequent progress updates or steering need the main session, or when it is small
  enough that the startup costs more than the work. Read-only work is a useful candidate, but
  bounded edits can qualify when ownership and verification are clear.
- Give a subagent the tier its own task warrants by the same triggers, not the session's: a
  mechanical step goes cheap, and a delegated review or investigation that an Escalate trigger
  matches goes up. In Claude Code, set the model on the spawn or in the agent definition; in a
  supporting Codex runtime, use the subagent settings above. On other agent surfaces, use only
  the delegation and model controls actually exposed there; do not assume local configuration
  applies.
- Fan out no wider than the number of independent workstreams, and keep the steps that need the
  user's answer in the main session.

Offer only agents the current runtime can actually spawn with the required model, effort, tools,
and permissions. A provider's API or another product's picker does not establish those capabilities.
Use the offer and approval flow in Pause unless the work is already authorized for delegation.

Where the runtime exposes no subagents, the choice is only between switching and staying.

On every surface, use the lowest exposed reasoning effort that reliably handles the task.

## Editing This Policy

For model releases, control changes, or a request to refresh recommendations, follow the
[model policy maintenance procedure](../../docs/model-policy-maintenance.md). It defines the
source checks, evidence record, criteria review, and verification before publication.

The hook reads this file at runtime and holds no copy of its own, so an edit here takes effect on
the next turn. Its inline policy contains only the three trigger bullets and the `## Tiers` and
`## Pause` sections, in that order. Context over 2,000 UTF-8 bytes becomes a reference to the
selected file; the model reads and applies those same parts. Anything preflight needs belongs in
one of them; the introduction above reaches only a session that loads this file as a skill. The contract
with the hook is the `## Tiers` heading, the `## Pause` heading, and the three `- **Escalate**:` /
`- **Downshift**:` / `- **Re-check**:` bullets. Renaming a heading drops that section from the
injected text; reshaping a bullet stops the file qualifying at all. A bullet ends at the next line
that starts with `- `, so a trigger cannot hold a nested list. A `###` subheading or a plain
paragraph inside a section is fine, and everything else is yours to rewrite.
