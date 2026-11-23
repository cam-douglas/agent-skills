# The evidence behind the rules

Read this when you need the evidence behind a context-engineering rule: to justify a recommendation, weigh a tradeoff, or answer "why". The numbers come from the studies listed at the end, compiled in November 2026. "Preprint" means not peer-reviewed.

## Contents
- Always-on files
- Length, position and number of instructions
- On-demand skills
- Routing
- Who writes the files
- Security
- Sources

## Always-on files
- **Agents obey always-on text, and it costs steps.**
  - Tools that a context file mentioned were used 1.6 times per task, against fewer than 0.01 when no file mentioned them.
  - Every kind of file raised cost by about 20% and added steps.
  - Files written by developers changed success by +2.4 points, which isn't significant.
  - Files written by an LLM lowered success in 5 of 8 settings, and mostly repeated the repo's own docs.
  - Overviews and directory listings didn't help agents reach the right file any sooner. [1]
- **Step-by-step procedures scored highest, and repository overviews among the lowest** (16.3% against 7.5% full passes). Files with 1–3 categories of instruction beat files with more, though the differences were small. [2]
- **Effects on efficiency vary.** One study measured 28.6% lower median runtime and 16.6% fewer output tokens, without measuring correctness. [3] Another found no measurable change in correctness. [4]
- **Long files are followed less reliably.** One client's documentation sets a ceiling of 200 lines and says imports don't reduce the cost. [5]

**So:** always-on text should hold only actionable facts the agent can't discover: exact commands, which tool to use, hard constraints and known traps.

## Length, position and number of instructions
- **Instruction count.** Even the best models followed only about 68% of 500 simultaneous instructions, and earlier instructions were followed more reliably than later ones. [6]
- **Input length.** Accuracy falls as input grows, even on simple tasks, and distractors make it worse. A focused input of about 300 tokens beat the full input of about 113k. [7]
- **Position.** Models make the least use of information in the middle of a long context. [8]

## On-demand skills
- **Curated skills help a lot.**
  - They raised pass rates from 33.9% to 50.5%, and every configuration improved.
  - Skills an agent wrote for itself scored 8–11.5 points below having no skills at all.
- **Two or three skills per task work best:** one skill gave +18.0 points, two or three gave +19.0, and four or more gave +10.1.
- **Compact beats comprehensive:** compact +19.0, standard +21.5, detailed +14.5, comprehensive +0.7. These buckets are confounded with task difficulty. [9]
- **Write for the checker:** focus on "verifier-facing detail an agent cannot infer", and say where the skill applies and what to fall back on. [9]
- **One vendor's test:**

  | Setup | Pass rate |
  |---|---|
  | No docs | 53% |
  | A skill | 53% (it was never invoked in 56% of runs) |
  | The skill plus an explicit instruction to use it | 79% |
  | An 8 KB index of the docs in AGENTS.md | 100% |

  "Explore the project first, then invoke the skill" worked better than "you MUST invoke the skill". The test hasn't been replicated. [10]

## Routing
- **Library size.** Selection accuracy stays above 90% up to about 20 skills, falls steadily beyond about 30, and reaches roughly 20% at 200.
  - Near-duplicate descriptions cost 7–63 points.
  - Routing coarse-to-fine (pick a group, then a skill) recovered 9–40 points. [11]
- **Shadowing.** Going from only the helpful skills to a 202-skill library cut the pass rate by 21 points. About two-thirds of that loss came from the agent picking the wrong skill or none. [12]
- **Retrieval.** Flat retrieval degrades at around 100 skills, and large libraries need pruning and merging. [13]

## Who writes the files
- **Gated beats ungated.** Context written by an LLM, or by the agent for itself, with no check is neutral to harmful. [1, 9] When the agent proposes and a verifier or reviewer gates, results improve.
- **Treat context as a playbook.** Context treated as an evolving "playbook", generated, reflected on and curated, gained +10.6%. Small incremental edits avoid the "context collapse" that full rewrites cause. [14]
- **Optimised versus curated.** A meta-agent with a reviewer and verifiers scored 60.7, against 56.4 for human-curated skills. It cost about 8.7M tokens per skill. [15]
- **Verifiers matter.** One system fell from 71.1% to 41.1% once its verifier was removed. [13]

## Security
- Marketplace skills that bundle scripts were 2.12 times more likely to contain vulnerabilities (a scan of 31k skills).
- 157 of 98k scanned skills were confirmed malicious.
- About 1,200 skills were compromised in a single campaign in January 2026. [16]

## Sources
1. Gloaguen et al., arXiv 2602.11988. ICLR 2026 workshop.
2. Polandra, Higo and Kula, arXiv 2610.21421. APSEC 2026.
3. Lulla et al., arXiv 2601.20404. ICSE 2026 workshop.
4. Khatri, arXiv 2607.27250. ACL 2026 workshop.
5. Claude Code memory documentation.
6. Jaroslawicz et al., IFScale, arXiv 2507.11538. NeurIPS 2025.
7. Chroma, *Context Rot*, 2025. Technical report.
8. Liu et al., *Lost in the Middle*. TACL 2024.
9. SkillsBench, arXiv 2602.12670. NeurIPS 2026.
10. Vercel, *AGENTS.md outperforms skills in our agent evals*, January 2026. Industry eval.
11. Skill scaling study, arXiv 2601.04748. Preprint.
12. Skill shadowing study, arXiv 2605.24050. Workshop preprint.
13. Li, *Dynamic Agent Skills* survey, arXiv 2607.10113. TMLR 2026.
14. Zhang et al., ACE, arXiv 2510.04618. ICLR 2026.
15. Skill∞, arXiv 2610.35434. Preprint.
16. Agent Skills in the Wild (2601.10338), Malicious Agent Skills (2602.06547) and Towards Secure Agent Skills (2604.02837). Preprints.
