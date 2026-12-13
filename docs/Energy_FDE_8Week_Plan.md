# Energy Forward Deployed Engineer — 8-Week Plan
**Dauemi Roy Burutolu · Start Wed 16 Dec 2026** (after Mon 14 Riyadh presentation, Tue 15 Atlas LinkedIn post)

Positioning: **Energy FDE for utilities, oil & gas, BESS operators.** Rare intersection: Niger Delta roots + BEng Mechanical (NDU) + MSc Renewable Energy (Hull) + MSc Sustainable Energy Futures (ECE Paris) + HOMER Pro/BESS modelling + Python/GIS + Atlas flagship. FDE hiring tests customer discovery, end-to-end delivery, Python, LLM agents/RAG, evals, cloud — not certificates.

Rule: every week ships a public artifact on GitHub (github.com/Dauemi). Learn 40%, build 60%.

## Week 1 (16–22 Dec) — Production Python + Atlas API
Learn: Anthropic courses (prompting/tool use), Pydantic, pytest, FastAPI.
Build: Atlas data API — wells/pipelines/terminals/flares as typed endpoints, tests, README with architecture diagram.
Deliverable: deployed API + GitHub release v1. Capstone Run 1 evidence logged.

## Week 2 (23–29 Dec) — TypeScript + full-stack shell
Learn: Full Stack Open (Helsinki) parts 0–3, React basics.
Build: operator console UI over Atlas API — search well/field/company, inspector, map embed.
Deliverable: live demo link. Christmas-light week: 1h/day minimum.

## Week 3 (30 Dec–5 Jan) — RAG over energy documents
Learn: OpenAI Cookbook retrieval, DeepLearning.AI RAG, embeddings/chunking/reranking.
Build: ask-the-Atlas RAG over NUPRC/NEITI/World Bank GFMR docs + your data dictionary; citations on every answer, refusal when unknown.
Deliverable: RAG demo + eval set v1 (50 questions).

## Week 4 (6–12 Jan) — Evals & observability
Learn: Hamel Husain evals, Anthropic eval notebooks, Langfuse/Phoenix tracing.
Build: eval harness — correctness, citation accuracy, latency, cost; regression run on every prompt/model change; dashboard.
Deliverable: published eval report (scores, failures, fixes). This is the FDE differentiator.

## Week 5 (13–19 Jan) — Agents + MCP
Learn: Anthropic Building Effective Agents, MCP docs, LangGraph (DeepLearning.AI Agentic AI).
Build: Atlas agent with narrow tools (query wells, trace barrel, size flare-gas microgrid via HOMER-ready calc, draft operator brief); human approval for writes; MCP server exposing Atlas tools.
Deliverable: agent demo video 2 min + MCP server on GitHub. Capstone Run 2 comparison.

## Week 6 (20–26 Jan) — Cloud deployment & security
Learn: Docker, CI/CD (GitHub Actions), one cloud (Azure/AWS free tier), secrets, auth, least-privilege.
Build: containerised deployment, staging/prod, logging, rate limits, cost guardrails.
Deliverable: production URL, uptime/cost dashboard screenshot, security note.

## Week 7 (27 Jan–2 Feb) — Customer discovery simulation
Learn: Palantir FDE writings, discovery/ROI framing.
Build: three operator personas (utility control room, BESS asset manager, oil & gas MRV lead); problem briefs, success metrics, pilot plan (90 days, data needed, risks); interview 2–3 energy contacts if possible, else simulated with documented assumptions.
Deliverable: pilot proposal PDF (CEO-ready, 4 pages).

## Week 8 (3–9 Feb) — Portfolio & applications
Build: portfolio page (Atlas + API + RAG + agent + evals), 90-second demo video, LinkedIn post #2, CV bullet rewrite (Energy FDE), GitHub pinned repos polished.
Targets: Palantir FDSE, Anthropic/OpenAI/Cohere/Mistral Applied AI, Databricks, energy-AI (enspired, ACCURE, Kraken/Octopus, GridBeyond, Habitat), utilities digital teams, BESS operators. April 2027 PFE as entry wedge.
Deliverable: 10 tailored applications/outreaches sent, tracker logged.

## Weekly rhythm
Mon learn · Tue–Thu build · Fri eval/test · Sat ship + write-up · Sun rest/review. ~8–10h/week alongside ECE/job search.

## Capstone integration
Atlas agent = capstone task: Run 1 (Week 1–3) vs Run 2 (Week 5) with documented problems/levers (context/workspace/instructions) in your own words for interviews.

## Success criteria by 9 Feb 2027
Live deployed system, eval report, MCP server, pilot proposal, demo video, 10 FDE-targeted applications. Proof over certificates.
