# Classification Guide

Every task in the framework is classified on three dimensions: AI suitability, volume, and judgment density. This file explains how to apply those classifications to your own task list.

The goal is a working map, not a perfect taxonomy. A classification that is 80% right and in use is more valuable than one that is 100% right and still in a spreadsheet.

---

## The three dimensions

### Dimension 1 — AI Suitability

Can an agent do this task today at acceptable quality? The three values:

**Now**
An agent can do this task today, with a real Brand Guardian system in place, at quality that is acceptable for the intended use. "Acceptable" does not mean indistinguishable from a skilled human. It means good enough to publish, send, or use without embarrassing the organization.

Indicators a task is `Now`:
- The task has a clear structure that can be specified in a prompt
- The quality criteria are explicit enough to evaluate programmatically
- The output does not depend on relationships, real-time judgment, or context that is not available in text form
- Errors are recoverable without significant cost to the business or the relationship

Examples: first-draft blog posts, ad copy variants, email subject line testing, research aggregation, reporting narrative, competitive monitoring alerts.

**Soon**
The model capability exists but the integration does not. The blocker is data access, tooling, or workflow integration rather than model quality. Twelve to eighteen month horizon for most organizations.

Indicators a task is `Soon`:
- You can describe exactly what the agent would need to do the task well, but that input data is not yet accessible in the right format
- The task requires real-time or proprietary data that is not yet connected to your AI tooling
- The workflow requires a human approval step that has not yet been designed for agent-in-the-loop operation

Examples: personalized outreach at scale (data integration is the blocker), intent-signal-triggered content (signal-to-workflow integration is the blocker), dynamic landing page generation (CMS integration is the blocker).

**Human**
This task requires judgment, relationship, or context that will not transfer to an agent inside any reasonable planning horizon. This is not a commentary on the long-term potential of AI. It is a practical assessment of what is ready to automate now.

Indicators a task is `Human`:
- The task requires reading political or relational context that is not captured in any data source
- A mistake here creates material, difficult-to-reverse risk
- The task output depends on named human credibility (a byline, a relationship, an executive's voice)
- The task involves real-time negotiation or judgment under uncertainty

Examples: ICP prioritization decisions, analyst relationship management, executive positioning decisions, crisis response, anything requiring named human perspective.

---

### Dimension 2 — Volume

How often does this task occur?

**H (High)**
Recurring weekly or more frequently, or occurs many times per campaign, per account, or per quarter. High-volume tasks are where automation has the most obvious leverage because the time savings compound quickly.

**M (Medium)**
Recurring monthly to quarterly. Worth automating when the task is also `Now` on AI suitability. Lower urgency than `H` tasks.

**L (Low)**
Annual or one-time. Automation is usually not worth the investment unless the task is also high judgment-density (in which case the risk of manual error is the driver, not the time savings).

---

### Dimension 3 — Judgment Density

What is the cost of a mistake on this task?

**H (High)**
A single mistake creates material risk: to the brand, the customer relationship, the legal position, or the competitive position. High judgment-density tasks require human review even when they are `AI Now` on suitability. The agent handles the draft; the human handles the decision.

**L (Low)**
Mistakes are recoverable. The work is iterative. A mistake on a low judgment-density task is a revision cycle, not a crisis.

---

## How to classify your task list

**Step 1 — List the tasks**
Start with the ten families in `task-families.md`. Walk through each family and list the specific tasks your organization actually does. Do not list tasks you think you should be doing. List what is happening now.

**Step 2 — Apply AI suitability**
For each task, ask: if we gave this to a well-prompted agent with access to our Brand Guardian and relevant context, would the output be acceptable? If yes, `Now`. If the blocker is integration rather than model quality, `Soon`. If the task requires judgment, relationship, or context that cannot be packaged as input, `Human`.

If you are uncertain, mark it `Soon`. Uncertain `Now` classifications lead to quality problems. Uncertain `Soon` classifications lead to a slightly delayed roadmap.

**Step 3 — Apply volume**
How many times does this task occur per month? More than four times per week on average: `H`. Monthly to quarterly: `M`. Annual or rare: `L`.

**Step 4 — Apply judgment density**
What happens if the output of this task is wrong? Material risk to brand, relationship, or legal position: `H`. Revision cycle: `L`.

**Step 5 — Read the combinations**

The most actionable combinations:

| Suitability | Volume | Judgment Density | Priority |
|-------------|--------|------------------|----------|
| Now | H | L | Automate first. Highest time-savings, lowest risk. |
| Now | H | H | Automate with mandatory human review checkpoint. High leverage, not zero risk. |
| Now | M | L | Automate in the second wave. Real savings, lower urgency. |
| Soon | H | L | Build the integration. The task is ready; the data connection is not. |
| Human | Any | H | Do not automate. This is where human judgment is the product. |
| Now | L | H | Consider a structured template with human completion rather than full automation. |

**Step 6 — Sequence**
Take your `Now / H / L` tasks and automate those first. Do not start with `Human` tasks because they are the most interesting or the most time-consuming. Start with the high-volume, low-risk tasks where the automation will work and the failure mode is a revision cycle.

---

## Common classification mistakes

**Classifying aspirationally**
Marking a task `Now` because you want it to be ready, not because the output quality is actually there. The fix: run the task through an agent with your actual Brand Guardian in place and evaluate the output honestly.

**Ignoring the Brand Guardian dependency**
Every `Now` classification assumes a real Brand Guardian system exists. Without it, `Now` tasks produce high-volume, inconsistent output. The volume makes the inconsistency worse, not better.

**Treating `Human` as a permanent classification**
`Human` means the task requires human judgment inside the current planning horizon, not forever. Revisit classifications quarterly. Some `Soon` tasks become `Now`. Some `Human` tasks become `Soon`.

**Starting with high judgment-density tasks**
The most common implementation mistake. Organizations want to automate executive communications or analyst-facing content because those tasks are high-value. They are also high-risk, and agent quality on judgment-dense tasks is where failures are most costly. Start with `L` judgment density and earn the right to move up.

---

## The output

A classified task list is the deliverable of a Decomposition Workshop. It answers three questions your team can act on immediately:

1. What can we automate this quarter?
2. What do we need to build the integration for in the next six months?
3. What should we stop thinking about automating for now?

That clarity is usually worth more than the automation itself.
