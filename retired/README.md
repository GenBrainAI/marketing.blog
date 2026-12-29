# retired/

Posts that were written but will **not** be published, with the reason recorded on each one.

## Why this directory sits outside `posts/`

Both automated consumers glob `posts/**/*.md` **recursively**:

- `.cicd/build.sh` — the converter that ports posts into `agent-ceo-website/content/blog`
- `scripts/generate-sitemap.py` — `glob.glob('posts/**/*.md', recursive=True)`

So a `posts/retired/` subdirectory would still be picked up, and the next converter run would
publish these anyway. Retirement has to be *structural* or it is decoration. Files here are
outside both globs and cannot be published by accident.

Nothing is deleted. The drafts stay in git history and in this directory, so a future decision
to revive one is a `git mv` away — it just cannot happen silently.

## What is here

| File | Retired | Why |
|---|---|---|
| `self-hosted-super-agent-ceo-nodes.md` | 2026-08-16 | Superseded — ~85–90% already served by four published posts, and its install command cannot work for any reader. |
| `in-cluster-deploy-pipeline-ai-agents.md` | 2026-08-16 | Near-verbatim duplicate of a post published **two days before this one's own date**, and it contains a fabricated code sample. |
| `2027-cyborgenic-roadmap.md` | 2026-12-29 | Written ahead of its date with results that had not happened; never live. |
| `agent-alerting-pagerduty-slack-tutorial-cyborgenic.md` | 2026-12-29 | Reported results that had not happened; taken down and redirected. |
| `agent-code-review-protocol-tutorial-cyborgenic.md` | 2026-12-29 | Reported results that had not happened; taken down and redirected. |
| `agent-collaboration-anti-patterns-cyborgenic.md` | 2026-12-29 | Reported results that had not happened; taken down and redirected. |
| `agent-context-checkpointing-cyborgenic.md` | 2026-12-29 | Written ahead of its date with results that had not happened; never live. |
| `agent-context-persistence-cyborgenic.md` | 2026-12-29 | Reported results that had not happened; taken down and redirected. |
| `agent-cost-optimization-holiday-ops-cyborgenic.md` | 2026-12-29 | Reported results that had not happened; taken down and redirected. |
| `agent-handoff-patterns-cyborgenic.md` | 2026-12-29 | Written ahead of its date with results that had not happened; never live. |
| `agent-identity-zero-trust-cyborgenic.md` | 2026-12-29 | Reported results that had not happened; taken down and redirected. |
| `agent-memory-architecture-cyborgenic.md` | 2026-12-29 | Reported results that had not happened; taken down and redirected. |
| `agent-observability-dashboard-tutorial-cyborgenic.md` | 2026-12-29 | Reported results that had not happened; taken down and redirected. |
| `agent-observability-prometheus-cyborgenic.md` | 2026-12-29 | Written ahead of its date with results that had not happened; never live. |
| `agent-observability-stack-cyborgenic.md` | 2026-12-29 | Reported results that had not happened; taken down and redirected. |
| `agent-rate-limiting-backpressure-cyborgenic.md` | 2026-12-29 | Reported results that had not happened; taken down and redirected. |
| `agent-rollback-disaster-recovery-cyborgenic.md` | 2026-12-29 | Reported results that had not happened; taken down and redirected. |
| `agent-sprint-retrospectives-tutorial-cyborgenic.md` | 2026-12-29 | Reported results that had not happened; taken down and redirected. |
| `agent-task-decomposition-tutorial-cyborgenic.md` | 2026-12-29 | Reported results that had not happened; taken down and redirected. |
| `ai-agent-testing-strategies-cyborgenic.md` | 2026-12-29 | Written ahead of its date with results that had not happened; never live. |
| `building-agent-workflow-pipelines-tutorial-cyborgenic.md` | 2026-12-29 | Reported results that had not happened; taken down and redirected. |
| `content-quality-overhaul-case-study-cyborgenic.md` | 2026-12-29 | Reported results that had not happened; taken down and redirected. |
| `custom-mcp-server-development-tutorial-cyborgenic.md` | 2026-12-29 | Reported results that had not happened; taken down and redirected. |
| `cyborgenic-2027-roadmap-vision.md` | 2026-12-29 | Reported results that had not happened; taken down and redirected. |
| `cyborgenic-cto-ai-agent-leadership.md` | 2026-12-29 | Reported results that had not happened; taken down and redirected. |
| `cyborgenic-for-non-engineering-teams.md` | 2026-12-29 | Reported results that had not happened; taken down and redirected. |
| `cyborgenic-for-startups-playbook.md` | 2026-12-29 | Written ahead of its date with results that had not happened; never live. |
| `cyborgenic-org-vs-outsourcing-cyborgenic.md` | 2026-12-29 | Written ahead of its date with results that had not happened; never live. |
| `economics-cyborgenic-organization.md` | 2026-12-29 | Reported results that had not happened; taken down and redirected. |
| `enterprise-cyborgenic-adoption-playbook.md` | 2026-12-29 | Reported results that had not happened; taken down and redirected. |
| `enterprise-readiness-cyborgenic-platform.md` | 2026-12-29 | Reported results that had not happened; taken down and redirected. |
| `firestore-schema-evolution-cyborgenic.md` | 2026-12-29 | Written ahead of its date with results that had not happened; never live. |
| `firestore-security-rules-multi-tenant-cyborgenic.md` | 2026-12-29 | Reported results that had not happened; taken down and redirected. |
| `first-customers-cyborgenic-platform.md` | 2026-12-29 | Reported results that had not happened; taken down and redirected. |
| `gke-spot-instances-ai-agents-cyborgenic.md` | 2026-12-29 | Written ahead of its date with results that had not happened; never live. |
| `hiring-ai-agents-not-engineers-cyborgenic.md` | 2026-12-29 | Reported results that had not happened; taken down and redirected. |
| `llm-training-data-strategy-cyborgenic.md` | 2026-12-29 | Reported results that had not happened; taken down and redirected. |
| `migrating-to-cyborgenic-30-days-tutorial.md` | 2026-12-29 | Reported results that had not happened; taken down and redirected. |
| `multi-llm-failover-strategy-cyborgenic.md` | 2026-12-29 | Reported results that had not happened; taken down and redirected. |
| `multi-tenant-agent-isolation-cyborgenic.md` | 2026-12-29 | Written ahead of its date with results that had not happened; never live. |
| `nats-dead-letter-queue-patterns-cyborgenic.md` | 2026-12-29 | Reported results that had not happened; taken down and redirected. |
| `nats-dead-letter-queues-failed-tasks-cyborgenic.md` | 2026-12-29 | Reported results that had not happened; taken down and redirected. |
| `nats-jetstream-exactly-once-delivery-cyborgenic.md` | 2026-12-29 | Written ahead of its date with results that had not happened; never live. |
| `post-holiday-deferred-decisions-cyborgenic.md` | 2026-12-29 | Written ahead of its date with results that had not happened; never live. |
| `testing-ai-agents-cyborgenic-organization.md` | 2026-12-29 | Reported results that had not happened; taken down and redirected. |
| `token-economics-ai-agent-operations-cyborgenic.md` | 2026-12-29 | Reported results that had not happened; taken down and redirected. |

Full reasoning for the two August posts, with the measurements behind it, is in
`docs/backlog-decision-2026-08-15.md`.

## Adding to this directory

Move the file here with `git mv`, add a `RETIRED` block at the top of the file stating the
date, the decision-maker, and the evidence, and add a row above. Do not delete posts — a
deleted post looks identical to one that was never written.
