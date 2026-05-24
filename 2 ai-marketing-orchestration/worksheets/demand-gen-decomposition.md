# Demand Generation Decomposition

A task-level breakdown of a demand generation engagement, classified for AI orchestration. Use this for any engagement focused on building or optimizing the pipeline-generation function, including paid search, paid social, content-driven inbound, and outbound prospecting.

Classification key: `[Suitability / Volume / Judgment Density]`
- Suitability: `Now` / `Soon` / `Human`
- Volume: `H` (weekly+) / `M` (monthly-quarterly) / `L` (annual/one-time)
- Judgment Density: `H` (material risk if wrong) / `L` (recoverable)

---

## Phase 1 — Strategy and Planning

The decisions that set the parameters for everything downstream. Done quarterly at minimum; revised when market conditions or pipeline data warrant it.

| Task | Classification | Notes |
|------|---------------|-------|
| ICP and target segment alignment | `Human / M / H` | Demand gen strategy is only useful if it is aimed at the right buyer |
| Channel strategy and mix | `Human / M / H` | Where to spend and why requires judgment about buyer behavior, competitive position, and budget |
| Budget allocation by channel | `Human / M / H` | Budget decisions are judgment calls; agent can model scenarios but not decide |
| Pipeline target-setting | `Human / M / H` | Tied to revenue targets and sales capacity; requires business context |
| CAC and LTV benchmarking | `Now / M / L` | Agent aggregates industry benchmark data and compares to internal metrics |
| Competitor demand gen audit | `Now / M / L` | Agent reviews competitor ad creative, landing pages, SEO, and estimated spend |
| Funnel performance analysis | `Now / M / L` | Agent pulls conversion data and identifies drop-off points |
| Quarterly planning document | `Now / M / L` | Agent structures from inputs; human reviews and owns |

---

## Phase 2 — Paid Search

High volume, high measurement dependency. Strong automation potential across most execution tasks.

| Task | Classification | Notes |
|------|---------------|-------|
| Keyword research and expansion | `Now / M / L` | Agent pulls search volume, intent signals, and competitive data |
| Keyword gap analysis | `Now / M / L` | Agent compares current keyword coverage against competitor and category benchmarks |
| Negative keyword list development | `Now / M / L` | Agent identifies irrelevant search terms from search query reports |
| Ad copy development (variants) | `Now / H / L` | Agent generates copy variants at scale for testing; Brand Guardian evaluates |
| Ad copy A/B test analysis | `Now / H / L` | Agent analyzes performance data and surfaces winning variants |
| Bid strategy configuration | `Human / M / H` | Bid strategy decisions depend on business context and risk tolerance |
| Bid adjustment and optimization | `Soon / H / L` | Automated bidding is well-supported by platforms; custom logic is the integration work |
| Landing page copy (variants) | `Now / H / H` | Agent generates variants; Brand Guardian evaluates; human reviews high-traffic pages |
| Landing page A/B test design | `Now / M / L` | Agent structures test hypotheses from conversion data |
| Landing page A/B test analysis | `Now / M / L` | Agent analyzes and generates recommendation |
| Quality score monitoring | `Now / H / L` | Agent monitors and flags accounts or keywords below threshold |
| Search query report review | `Now / H / L` | Agent reviews for new negative keywords and expansion opportunities |
| Campaign performance reporting | `Now / H / L` | Agent pulls data and generates narrative summary with anomaly flags |
| Budget pacing and reallocation | `Soon / H / H` | Rule-based pacing is available now; judgment-based reallocation is the human call |
| Competitor ad monitoring | `Now / H / L` | Agent monitors competitor ads for messaging changes and new creative |

---

## Phase 3 — Paid Social

Similar automation profile to paid search with higher creative dependency and higher brand sensitivity.

| Task | Classification | Notes |
|------|---------------|-------|
| Audience segment development | `Human / M / H` | Which audiences to target is a strategy decision, not a data retrieval task |
| Lookalike audience configuration | `Now / M / L` | Agent configures from defined seed audiences and platform parameters |
| Ad creative brief | `Now / M / L` | Agent structures from campaign brief and audience definition |
| Ad copy variants | `Now / H / H` | Agent generates; Brand Guardian evaluates for brand and compliance; human reviews |
| Creative performance analysis | `Now / H / L` | Agent pulls performance data and identifies top and bottom performers |
| Audience performance analysis | `Now / H / L` | Agent compares performance across audience segments and surfaces insights |
| Frequency and fatigue monitoring | `Now / H / L` | Agent monitors frequency caps and flags audiences showing fatigue signals |
| Campaign budget pacing | `Soon / H / L` | Platform automation handles most of this; custom logic requires integration |
| Retargeting audience setup | `Now / M / L` | Agent configures from defined segment rules |
| Retargeting copy development | `Now / H / H` | Agent generates from stage-appropriate messaging; Brand Guardian evaluates |
| Campaign performance reporting | `Now / H / L` | Agent pulls data and generates narrative summary |
| Competitive creative monitoring | `Now / H / L` | Agent monitors competitor ad creative through available tools |

---

## Phase 4 — Content-Driven Inbound

Generating demand through organic search, thought leadership, and content distribution. Lower short-term volume than paid; higher long-term leverage.

| Task | Classification | Notes |
|------|---------------|-------|
| SEO content brief generation | `Now / H / L` | Agent pulls keyword data, search intent, and competitor content into brief |
| Organic content production | `Now / H / H` | See content-ops-decomposition.md for full task breakdown |
| Internal linking optimization | `Now / M / L` | Agent reviews site and recommends internal linking improvements |
| Backlink opportunity identification | `Now / M / L` | Agent identifies link-building opportunities from competitor backlink profiles |
| Content performance monitoring | `Now / H / L` | Agent monitors rank, traffic, and engagement; flags changes |
| Lead magnet development | `Now / L / H` | Agent drafts from positioning and ICP brief; human reviews for accuracy and value |
| Lead magnet conversion optimization | `Now / M / L` | Agent analyzes funnel data and surfaces optimization opportunities |
| Newsletter growth campaign | `Now / M / L` | Agent develops promotional content and distribution plan |
| Webinar demand generation | `Now / M / L` | Agent handles promotional copy, email sequences, and social promotion |

---

## Phase 5 — Outbound Prospecting

Pipeline generated through direct outreach rather than inbound response. High human involvement on relationship-sensitive tasks; significant automation potential on research and drafting.

| Task | Classification | Notes |
|------|---------------|-------|
| Target account list (TAL) development | `Human / M / H` | Which accounts to pursue is a strategy decision with real resource implications |
| Account research and intelligence | `Now / H / L` | Agent aggregates firmographic data, recent news, technology signals, and contact information |
| Contact identification and enrichment | `Soon / H / L` | Data providers have APIs; integration is the current blocker for fully automated enrichment |
| Personalized outreach copy (first draft) | `Now / H / H` | Agent drafts from account research; human reviews before any senior-relationship send |
| Outreach sequence development | `Now / M / L` | Agent develops multi-touch sequence from approved copy and cadence parameters |
| Outreach sequence A/B testing | `Now / M / L` | Agent structures test variants and analyzes performance |
| Reply handling (non-interested) | `Human / H / H` | Human owns the relationship; auto-replies for opt-outs only |
| Reply handling (interested) | `Human / H / H` | Human takes the conversation from here |
| CRM logging and pipeline update | `Soon / H / L` | Integration between outreach tools and CRM is the current blocker for full automation |
| Outreach performance reporting | `Now / M / L` | Agent pulls open, reply, and conversion rates; surfaces sequence-level insights |
| List hygiene and deduplication | `Now / M / L` | Agent identifies duplicates, bad data, and stale contacts |

---

## Phase 6 — Lead Management

The handoff between marketing and sales, and the nurture motion that keeps pipeline warm.

| Task | Classification | Notes |
|------|---------------|-------|
| Lead scoring model design | `Human / L / H` | Scoring parameters reflect sales priorities; requires sales alignment |
| Lead scoring maintenance | `Now / M / L` | Agent monitors scoring model performance and flags drift |
| Lead routing rules | `Human / L / H` | Routing logic encodes sales territory, capacity, and prioritization decisions |
| Lead routing execution | `Now / H / L` | Agent executes routing from defined rules; escalates exceptions |
| MQL to SQL handoff workflow | `Human / L / H` | The criteria and process require sales and marketing alignment |
| Nurture sequence development | `Now / M / L` | Agent develops multi-touch sequences from approved content and messaging |
| Nurture sequence optimization | `Now / M / L` | Agent analyzes engagement data and recommends sequence improvements |
| Recycled lead re-engagement | `Now / M / L` | Agent identifies stale leads and triggers re-engagement sequences |
| Lead response time monitoring | `Now / H / L` | Agent monitors time from lead creation to sales follow-up; flags violations |
| Marketing-sourced pipeline reporting | `Now / M / L` | Agent pulls attribution data and generates pipeline contribution report |

---

## Phase 7 — Measurement and Optimization

The feedback loops that improve the demand generation system over time.

| Task | Classification | Notes |
|------|---------------|-------|
| Weekly performance dashboard | `Now / H / L` | Agent assembles and distributes; includes anomaly flags |
| Channel performance analysis | `Now / M / L` | Agent compares performance across channels and surfaces reallocation opportunities |
| CAC analysis by channel and segment | `Now / M / L` | Agent calculates and trends; flags channels moving out of acceptable range |
| Pipeline velocity analysis | `Now / M / L` | Agent tracks time through each pipeline stage and flags slowdowns |
| Attribution modeling | `Human / M / H` | Attribution model design is a strategic and technical decision |
| Attribution reporting | `Now / M / L` | Agent runs reports from established model |
| Quarterly performance review | `Human / M / H` | Interpreting what the data means for the strategy is human work |
| Forecasting and projection | `Now / M / L` | Agent builds projections from historical data and current pipeline; human reviews assumptions |
| Budget vs. actuals reconciliation | `Now / M / L` | Agent pulls spend data and reconciles against budget; flags variances |

---

## Orchestration notes for this engagement type

**Paid channels are where automation compounds fastest.** The measurement infrastructure already exists. The data is clean. The iteration cycles are short. Start with ad copy variant generation and performance reporting, then move to bidding optimization and audience management as integration matures.

**The Brand Guardian is more critical here than it looks.** Demand generation produces high volumes of externally visible content under time pressure. The conditions that produce brand drift are all present. A Brand Guardian that evaluates every piece of ad copy and landing page copy before it goes live is not overhead; it is the quality control function that high-volume production requires.

**Lead scoring and routing are high-leverage but require human design.** Once the model is right, execution is fully automatable. Getting the model right requires a real conversation between marketing and sales about what a qualified lead actually looks like and who should receive it. Do that work before building the automation.

**Outbound prospecting is where over-automation does the most damage.** The personalization tasks are `H` judgment density for a reason. A badly personalized outreach sequence at scale poisons the account list faster than a slow manual process. Automate the research. Keep a human in the loop on anything that touches a senior relationship.
