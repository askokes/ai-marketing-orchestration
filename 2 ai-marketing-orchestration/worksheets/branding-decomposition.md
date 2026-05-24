# Branding Engagement Decomposition

A task-level breakdown of a branding engagement, classified for AI orchestration. Use this as a starting point for any engagement where the primary deliverable is brand positioning, messaging architecture, or visual identity.

Classification key: `[Suitability / Volume / Judgment Density]`
- Suitability: `Now` / `Soon` / `Human`
- Volume: `H` (weekly+) / `M` (monthly-quarterly) / `L` (annual/one-time)
- Judgment Density: `H` (material risk if wrong) / `L` (recoverable)

---

## Phase 1 — Discovery and Research

The work of understanding where the brand is before deciding where it should go. High human involvement. The inputs to this phase determine the quality of everything that follows.

| Task | Classification | Notes |
|------|---------------|-------|
| Stakeholder interview design | `Human / L / H` | Interview structure should reflect specific strategic questions, not a generic template |
| Stakeholder interview facilitation | `Human / L / H` | Reading the room, following threads, probing for what is not being said |
| Stakeholder interview synthesis | `Now / L / H` | Agent can synthesize transcripts; human reviews for themes that require interpretation |
| Competitive brand audit (research aggregation) | `Now / L / L` | Agent pulls positioning, messaging, visual identity from public sources |
| Competitive brand audit (analysis and implication) | `Human / L / H` | Strategic implication of what competitors are doing is judgment work |
| Customer interview design | `Human / L / H` | Same as stakeholder interview design |
| Customer interview facilitation | `Human / L / H` | Same as stakeholder interview facilitation |
| Customer interview synthesis and verbatim extraction | `Now / L / L` | Agent can synthesize and pull representative quotes from transcripts |
| Win/loss interview design | `Human / L / H` | Requires understanding of what the sales team is actually losing on |
| Win/loss interview facilitation | `Human / L / H` | Sensitive conversations; not agent territory |
| Win/loss synthesis | `Now / L / L` | Pattern recognition across transcripts is a strong agent use case |
| Market and category research | `Now / L / L` | Research aggregation; agent does the pulling, human does the interpreting |
| Brand perception audit (internal) | `Now / L / L` | Survey design is human work; response analysis is agent work |
| Brand perception audit (external, if research exists) | `Now / L / L` | Same split |
| Current messaging audit | `Now / L / L` | Agent reviews existing website, decks, collateral for messaging consistency |

---

## Phase 2 — Positioning and Messaging

The work of deciding what the brand stands for, how it articulates that, and to whom. Highest judgment density in the engagement.

| Task | Classification | Notes |
|------|---------------|-------|
| Positioning territory development (options) | `Human / L / H` | The strategic call on where to compete is not agent work |
| Positioning territory stress-testing | `Now / L / H` | Agent can generate counterarguments, competitive responses, and buyer objections for each territory |
| Positioning territory selection | `Human / L / H` | This is the decision that everything else flows from |
| Core positioning statement drafting | `Now / L / H` | Agent drafts from brief; human makes the final call on every word |
| Messaging hierarchy development | `Human / L / H` | The architecture of claims and proof points requires strategic judgment |
| Tagline development (options) | `Now / L / H` | Agent generates options at volume; human selects and refines |
| Tagline stress-testing | `Now / L / H` | Agent can check for trademark conflicts, international meaning issues, competitor proximity |
| Value proposition by segment | `Now / L / H` | Agent drafts from positioning brief; human reviews for accuracy and resonance |
| Proof point development | `Now / L / L` | Agent assembles from existing case studies, data, and claims inventory |
| Claims inventory and audit | `Now / L / H` | Agent reviews all existing claims for accuracy, consistency, and legal risk flags |
| Messaging matrix (audience x message) | `Now / L / L` | Well-suited to structured agent output from a completed positioning brief |
| Tone and voice standards | `Human / L / H` | Voice is a leadership decision; it has to be owned, not generated |

---

## Phase 3 — Brand Expression

Translating the positioning and messaging into guidelines that the rest of the organization can use.

| Task | Classification | Notes |
|------|---------------|-------|
| Brand narrative (long form) | `Now / L / H` | Agent drafts from positioning; senior human edits to ensure it actually sounds like the company |
| Executive talking points | `Now / L / H` | Agent generates from messaging hierarchy; executive reviews and owns |
| Brand guidelines document (written sections) | `Now / L / L` | Agent drafts from inputs; human reviews |
| Brand guidelines document (visual direction) | `Human / L / H` | Visual identity direction is a design and leadership decision |
| Visual identity brief for design team or agency | `Now / L / L` | Agent structures brief from discovery inputs; human reviews |
| Name and descriptor copy (product, service, feature) | `Now / L / H` | Agent generates options; human decides |
| Boilerplate copy (about us, for press releases, etc.) | `Now / L / L` | Clean agent use case; Brand Guardian evaluates output |
| FAQ document for internal use | `Now / L / L` | Agent drafts from positioning; low judgment density |
| Internal launch communications | `Now / L / L` | Agent drafts; human reviews for organizational sensitivity |

---

## Phase 4 — Activation

Rolling the brand out across channels and teams. High volume relative to earlier phases.

| Task | Classification | Notes |
|------|---------------|-------|
| Website copy rewrite | `Now / H / H` | Agent handles drafting at volume; Brand Guardian evaluates; human makes final calls on key pages |
| LinkedIn company page copy | `Now / L / L` | Clean agent task |
| Sales deck narrative update | `Now / L / H` | Agent restructures from new positioning; human reviews for sales context fit |
| Email signature standards | `Now / L / L` | Agent drafts; Brand Guardian evaluates |
| Sales enablement content update (battle cards, one-pagers) | `Now / M / H` | Agent updates from new positioning; human reviews for competitive accuracy |
| Social media brand voice guide and examples | `Now / L / L` | Agent generates examples from voice standards; human selects and refines |
| PR and media messaging prep | `Human / L / H` | Media relationships and message discipline require human ownership |
| Brand training for internal teams | `Human / L / H` | Training sessions require human facilitation; content can be agent-drafted |
| Brand compliance review (ongoing) | `Now / H / L` | Agent monitors new content against brand standards; flags for human review |

---

## Phase 5 — Measurement and Governance

The ongoing work of protecting and evolving the brand after launch.

| Task | Classification | Notes |
|------|---------------|-------|
| Brand consistency monitoring (owned channels) | `Now / H / L` | Agent monitors new content for brand compliance |
| Brand perception tracking (if research is running) | `Now / M / L` | Agent synthesizes survey or social listening data |
| Brand audit (annual) | `Now / L / L` | Agent reviews all channels; human interprets findings |
| Positioning review and refresh | `Human / L / H` | Strategic decision; requires market context and leadership judgment |
| Brand governance committee facilitation | `Human / M / H` | Human work; agent can prepare agenda and summarize decisions |
| Competitor brand monitoring | `Now / H / L` | Agent monitors competitor websites, social, and press for positioning changes |

---

## Orchestration notes for this engagement type

**Brand Guardian dependency is highest here.** A branding engagement produces the Brand Guardian system as a deliverable. Until it exists, every AI output in the engagement is operating without the guardrail it is supposed to enforce. Sequence accordingly: complete the core positioning and voice standards first, encode them into the Brand Guardian, then use agents for the high-volume expression work in Phases 3 and 4.

**The human escalation trigger matters.** Branding work surfaces in external contexts where the cost of an error is high: press, investor materials, customer conversations. Set the Brand Guardian escalation threshold conservatively and review flagged outputs personally.

**Discovery phase data is the key input.** Agent output in Phases 2 and 3 is only as good as the discovery data it draws from. Invest in the human-led discovery work. The payoff is faster, higher-quality agent output in every downstream phase.
