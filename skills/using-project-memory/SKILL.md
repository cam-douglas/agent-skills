---
name: using-project-memory
description: Routes project memory between local files and one Hindsight Cloud bank. Use when resuming a project, storing a durable decision, recalling a past fact, or setting up a memory bank or knowledge bank. Not for ordinary coding, and not for the local STATE pass (recording-memory). Not for a Hindsight manual page (hindsight-docs, one page).
---

# Using project memory

Local files are the default. Hindsight is the cloud copy for facts that must survive across chats. A call to Hindsight spends the account credit. The first accounts start with $5. Retain is about $10 per million tokens. Recall is about $0.75 per million tokens. Reflect is about $0.05 a call. Knowledge search is about $0.002, and a reranked search is about $0.0045.

## Which store

1. A working snapshot, a pass log, or a durable note in this repo: `recording-memory`. Do not send that write to Hindsight.
2. A fact that a later chat in this same repo should be able to recall without opening the local files: one Hindsight retain, after the local write.
3. A question about what was decided here before: one Hindsight recall. If `<repo>/.cursor/STATE.md` already answers it, stop there.
4. A reasoned answer over several memories: one reflect. Do this rarely.

## Banks

Hindsight isolates memory by bank. Use one memory bank for the whole repo. The bank id is the repo directory name. Subagents share that bank. Tag a memory `agent:<name>` when the writer is a subagent. Do not create a bank per chat, per agent, or per task.

Use one knowledge bank per repo, id `<repo>-docs`, for documents the user asks to file. A knowledge bank stores what you upload. It does not learn. Link it to the memory bank in the Cloud bank settings so reflect can prefer the documents. Recall does not read the knowledge bank. Do not ingest the repository.

Bank ids are unique across both kinds of bank, so the knowledge bank cannot reuse the memory bank id.

## Calls

- Retain a few sentences: the decision, the constraint, and the date. Never retain a transcript, a diff, a secret, or a whole file.
- Recall with a small token budget. One query. Do not page through results.
- Leave reranking off. Leave Iris, the vision extractor, off.
- Leave mental-model auto-refresh off. A mental model is a cached answer for a question this repo asks often. Create one only after the same recall has happened repeatedly.
- Do not create banks from a tool call, and do not call retain just to test the key. Create the knowledge bank from the Cloud dashboard when the user asks to file documents.

## One page of the manual

Hindsight here is Cloud only. Do not start a local daemon unless the owner asks.

The manual is the `hindsight-docs` skill. Open exactly one file from this map. Do not open the old `~/.agents/memory/references` index. Do not glob the manual. Do not read `openapi.json`. Do not open a second page unless the owner asks for a different step.

| You are doing | Open this one file |
|---|---|
| Deciding how to write a memory | `references/best-practices.md` |
| Storing a fact | `references/developer/api/retain.md` |
| Asking what was stored | `references/developer/api/recall.md` |
| Reasoning over several memories | `references/developer/api/reflect.md` |
| Creating or naming a bank | `references/developer/api/memory-banks.md` |
| Checking what a call costs | `references/cloud-enterprise/hindsight-cloud.md` |
| Reading an environment name | `references/developer/configuration.md` |
| Installing the agent skill itself | `references/sdks/integrations/skills.md` |
| Local daemon, only if the owner asked | `references/sdks/embed.md` |
