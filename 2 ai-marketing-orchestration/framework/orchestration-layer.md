# The Orchestration Layer

You can automate 130 tasks. If they are not routed consistently, evaluated consistently, and checked against a shared standard, you have 130 independent automations instead of a marketing operating model.

The orchestration layer is the 15 components that make the difference.

This is not a task family. It does not produce deliverables the way content production or demand generation does. It is the connective tissue: routing logic, quality gates, feedback loops, and the coordination mechanisms that let humans and agents work as one system instead of two parallel tracks.

Most AI-in-marketing conversations skip this layer entirely. That is why most AI-in-marketing implementations plateau.

---

## The 15 components

### 01 — Brand Guardian System

A centralized evaluation layer that every AI-generated output passes through before leaving the system. Checks for brand voice, tone, compliance with messaging architecture, and legal or regulatory flags.

Without a Brand Guardian, every agent operates with its own interpretation of the brand. Output variance compounds over volume. The brand drifts in ways that are invisible until they are visible to the wrong person at the wrong time.

**What it contains:**
- Brand voice and tone standards in a format an agent can evaluate against
- Messaging hierarchy (positioning, proof points, forbidden claims)
- Regulatory and legal constraints by content type and geography
- A scoring rubric for evaluating outputs before release
- A human escalation trigger for outputs that fall outside acceptable range

**What it is not:**
A style guide PDF. Style guides are written for humans. A Brand Guardian system is designed for machine evaluation.

---

### 02 — Task Routing Logic

The rules that determine which agent or person handles which task type, based on the task's classification (AI suitability, volume, judgment density) and the current state of the queue.

Routing logic is where the classification framework (see `classification-guide.md`) becomes operational. A task classified as `AI Now / H / L` routes differently than one classified as `Human / L / H`. The routing layer enforces that distinction at scale.

**What it contains:**
- A routing table mapping task types to handlers (agent, human, or human-in-the-loop)
- Priority logic for high-urgency tasks
- Overflow rules when a handler is at capacity
- Escalation paths for edge cases

---

### 03 — Quality Evaluation Harness

A structured process for scoring outputs against defined quality criteria before they are approved or published. Distinct from the Brand Guardian in that it evaluates functional quality (is this a good piece of content?) rather than brand compliance (does this sound like us?).

**What it contains:**
- Quality rubrics by content type (blog, email, social, sales enablement, etc.)
- A scoring mechanism (human review, automated evaluation, or hybrid)
- Thresholds for approval, revision, and rejection
- A log of quality scores over time for trend analysis

---

### 04 — Human-in-the-Loop Checkpoints

Defined points in each workflow where a human makes a decision before the work continues. Not every task needs a checkpoint. The orchestration layer defines which ones do and what the human is actually deciding at each one.

Most organizations do this informally. Making it explicit reduces latency (because the human knows when they are needed) and reduces errors (because the human knows what they are deciding).

**Common checkpoint types:**
- Creative direction approval before content production begins
- Final review before anything is published externally
- Strategic sign-off before a campaign launches
- Exception handling when an agent produces output outside expected parameters

---

### 05 — Feedback Loops

The mechanism by which agent performance improves over time without requiring full retraining. Feedback loops capture what worked, what did not, and why, and route that signal back to the relevant part of the system.

**What it contains:**
- Performance tracking by task type and agent
- A structured format for capturing human feedback on agent outputs
- A process for incorporating feedback into prompts, routing rules, or Brand Guardian criteria
- A review cadence for assessing whether performance is improving

---

### 06 — Content Calendar and Work Queue Management

A centralized view of what is being produced, by whom or what, for which audience, on which timeline. Prevents duplication, surfaces capacity constraints, and makes the production pipeline visible to the people who need to see it.

This sounds like project management. It is. The difference is that it is designed to manage both human and agent workloads simultaneously.

---

### 07 — Prompt Library and Version Control

A managed library of approved prompts for recurring task types, with version history. When a prompt is updated, the update is tracked and the reasons are documented.

Without this, prompts exist in individual tools, conversations, or personal files. The organization's accumulated prompt knowledge walks out the door with whoever built it.

---

### 08 — Data and Context Management

The system that gives agents access to the information they need to do their work, including brand assets, audience data, historical campaign performance, product information, and CRM data.

Agents are only as good as their context. A content agent with no access to ICP data produces generic content. The same agent with clean, current audience context produces something worth publishing.

---

### 09 — Compliance and Approval Workflow

The formal process by which content requiring legal, regulatory, or executive review gets reviewed, marked as approved, and cleared for release. Separate from the Brand Guardian and quality evaluation because compliance review often involves people outside the marketing function.

**Common approval requirements:**
- Legal review for claims-heavy content
- Compliance review for regulated industries
- PR review for anything involving named executives or sensitive topics
- Executive approval for board-level or investor-facing materials

---

### 10 — Performance Reporting Layer

Standardized dashboards and reporting that surface the metrics that matter, at the cadence that is useful, to the people who need to see them. Designed to answer questions, not to display data.

The distinction matters because most marketing reporting is data display. The orchestration layer's reporting is question-answering: is pipeline on track? Which channel is producing the best-quality leads? Which content is moving accounts? Is the AI implementation improving over time?

---

### 11 — Agent Evaluation and Benchmarking

A regular process for evaluating agent performance against human performance on the same task types. Used to make promotion decisions (move a task from `Human` to `AI Now`) and demotion decisions (move a task back if quality has slipped).

---

### 12 — Vendor and Tool Integration Layer

The technical connective tissue between the tools in the marketing stack. Most marketing stacks are not integrated by design; they are integrated by accumulation. The integration layer makes the connections explicit and manageable.

---

### 13 — Knowledge Base and Institutional Memory

A structured repository of decisions, rationales, lessons, and institutional knowledge that the marketing function has accumulated. Accessible to agents as context and to humans as reference.

This is the piece most organizations skip. It is also the piece that makes the whole system more valuable over time rather than less.

---

### 14 — Access Control and Permissions

The rules that govern which agents and humans have access to which tools, data, and capabilities. Boring until something goes wrong.

---

### 15 — Operating Rhythm and Cadence

The defined schedule of planning, review, and coordination that keeps the system running. Weekly work queue reviews. Monthly performance reviews. Quarterly strategy and roadmap sessions. Annual planning.

An orchestration layer without an operating rhythm is a system that runs until something breaks and no one notices.

---

## Why this layer is underfunded

Every vendor in the AI-in-marketing space sells task automation. Content generation, ad copy, email sequences, social posts. There is a real market for that and the tools are genuinely useful.

None of them sell orchestration. Partly because it is harder to package. Partly because buyers do not know to ask for it. Partly because the value compounds over time in ways that are difficult to demonstrate in a demo.

The result is that most organizations end up with a collection of useful automations that do not add up to a functional operating model. They automate the tasks without building the system.

The orchestration layer is what makes the system.

---

## Related files

- `task-families.md` — the ten families and the tasks within them
- `classification-guide.md` — how to classify tasks on the three dimensions
