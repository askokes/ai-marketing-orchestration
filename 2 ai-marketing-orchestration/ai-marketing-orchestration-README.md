# AI Marketing Orchestration

A working framework for decomposing a modern marketing function into roughly 200 micro-tasks, classifying each one for AI suitability, and designing the orchestration layer that ties agents and people together.

This is the core IP behind [Pivot AI Global](https://pivotaiglobal.com). It started as an internal operating model built from running marketing inside global services companies. It became a framework when the pattern kept showing up: every marketing leader who struggled with AI adoption was struggling with the same thing. They were treating marketing as one job instead of two hundred.

---

## The thesis

A modern marketing function is not a department. It is a collection of roughly 200 distinct tasks across ten families, each with different characteristics:

- **AI suitability** — can an agent do this today at acceptable quality, is the capability 12-18 months out, or does this require judgment that won't transfer to an agent inside any reasonable planning horizon?
- **Volume** — does this task recur weekly, monthly, or annually?
- **Judgment density** — does a single mistake here create material risk to the brand, the relationship, or the legal position?

Most marketing software treats the function as a single surface. The orchestration layer that connects 200 distinct tasks into a coherent operating model is the missing category. No current tool ships it as a system.

---

## Task families

The framework organizes tasks into ten families:

1. Audience and ICP work
2. Content production
3. Demand generation
4. ABM execution
5. Brand and communications
6. Sales enablement
7. Marketing operations
8. Customer marketing
9. Events
10. Strategy and planning

Plus a separate **orchestration layer** of 15 components. The orchestration layer is not a task family. It is the connective tissue: the Brand Guardian system, the routing logic, the quality evaluation layer, the human-in-the-loop checkpoints, and the workflow primitives that hold everything else together.

---

## Classification system

Each task is classified on three dimensions:

**AI suitability**
- `Now` — an agent can do this today at acceptable quality, assuming a real Brand Guardian system is in place
- `Soon` — the capability exists; integration is the blocker; 12-18 month horizon
- `Human` — requires judgment, relationship, or context that will not transfer to an agent in the planning horizon

**Volume**
- `H` — recurring weekly or more, or many per campaign or account
- `M` — recurring monthly to quarterly
- `L` — annual or one-time

**Judgment density**
- `H` — a single mistake creates material risk to brand, legal standing, or customer trust
- `L` — mistakes are recoverable; work is iterative

---

## What's in this repository

```
/framework
  task-families.md          Ten families with descriptions and example tasks
  orchestration-layer.md    The 15 orchestration components and what each does
  classification-guide.md   How to apply the three-dimension classification

/worksheets
  branding-decomposition.md         Decomposition for a branding engagement
  content-ops-decomposition.md      Decomposition for content and messaging operations
  demand-gen-decomposition.md       Decomposition for SEM-style demand generation

/tools
  classify.py               Script to classify a task list against the three dimensions
  export.py                 Export a classified task list to CSV or markdown
```

---

## How to use it

**For operators running a marketing function:**
Start with `framework/task-families.md`. Walk your team through each family and mark which tasks you currently own, which are delegated, and which are not being done at all. That gap map is usually the first useful output.

**For operators evaluating AI adoption:**
Apply the classification guide to your own task list. The `Now` tasks are where you start. The `Human / High judgment-density` tasks are where you do not start, regardless of what a vendor tells you.

**For a structured client engagement:**
The worksheets in `/worksheets` are the starting point for a Decomposition Workshop: a 90-minute session that produces a custom version of this framework for a specific client's marketing function.

---

## The orchestration layer

The orchestration layer gets its own section because it is the piece that most AI-in-marketing conversations skip.

You can automate 130 tasks. If they are not routed consistently, evaluated consistently, and checked against a shared brand and compliance standard, you have 130 independent automations instead of a marketing operating model. The orchestration layer is what makes the difference.

The 15 components include:

- Brand Guardian system (voice, tone, and compliance evaluation on every output)
- Task routing logic (which agent or person handles which task type)
- Quality evaluation harness (how outputs are scored before they leave the system)
- Human-in-the-loop checkpoints (where judgment is required before moving forward)
- Feedback loops (how agent behavior improves over time without retraining)

Full detail in `framework/orchestration-layer.md`.

---

## Background

This framework was developed from running marketing functions inside global business process services companies over 20+ years, including 12 years as CMO at a company with operations across ten countries. The decomposition came from a real problem: how do you keep a marketing function shipping through structural change, and how do you reposition a services brand credibly when the underlying business is transforming?

The AI orchestration layer came later, from watching every vendor in the space solve individual tasks without solving the coordination problem.

---

## Related

- [Pivot AI Global](https://pivotaiglobal.com) — fractional CMO, strategic advisory, and decomposition workshops
- [The 200 Tasks of Modern Marketing](#) — the full essay (link when published)

---

## License

The framework structure, classification system, and orchestration layer design are original work by Andrew Kokes / Pivot AI Global, LLC. The worksheets and tools are shared here for learning and adaptation. If you use this in client work, attribution is appreciated but not required. If you build something interesting on top of it, I'd like to hear about it.

[hello@pivotaiglobal.com](mailto:hello@pivotaiglobal.com)
