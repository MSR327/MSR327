<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" alt="Srishanth: LLM inference and evals, agents and reinforcement learning" width="100%">
</picture>
</p>

I'm an Electrical Engineering student at IIT Kharagpur (class of 2027). I work on **LLM inference and evals**, **agents over MCP**, and **reinforcement learning**.

**[Try a live demo](https://huggingface.co/spaces/srish327/skill-extractor)** · [LinkedIn](https://www.linkedin.com/in/sri-shanth-reddy) · [Hugging Face](https://huggingface.co/srish327) · [Codeforces](https://codeforces.com/profile/Srishanthreddy) · [srishanth327@gmail.com](mailto:srishanth327@gmail.com)

## 💼 Experience

**MathWorks**, Engineering Development Intern (May to July 2026)

- Built 5 AI skill plugins over MCP that write requirements, generate constraints, verify models and make guarded fixes. They work with any MCP-capable coding agent.
- Automated 27 requirements across 6 subsystems and added 17 physics-based constraints for electric and hybrid vehicle models.

## 🔬 Small models, measured properly

Three projects that build on each other: extract skills from job posts, match them to a resume, then shrink the LLM that explains the match.

| Project | What it does | Result |
|---|---|---|
| **[skillspan-ner](https://github.com/MSR327/skillspan-ner)** · [demo](https://huggingface.co/spaces/srish327/skill-extractor) | Fine-tuned DeBERTa-v3 + CRF that finds skills in job posts | **0.645 F1** on the SkillSpan test set |
| **[resume-job-matcher](https://github.com/MSR327/resume-job-matcher)** · [demo](https://resume-job-matcher-msr.streamlit.app) | BM25 + embeddings over 7,817 real postings, with LLM explanations checked against the source | **95%** of explanation quotes are verbatim |
| **[explain-distill](https://github.com/MSR327/explain-distill)** · [model](https://huggingface.co/srish327/qwen3-0.6b-explain) | QLoRA distillation of that explainer into Qwen3 0.6B, 1.7B and 4B | 0.6B strict pass rate up from **19.7% to 50.3%** |

## 🤖 Agents and inference

- **[iitkgp-erp-mcp](https://github.com/MSR327/iitkgp-erp-mcp)**: an MCP server with 28 tools that lets any AI agent read my college ERP, from grades and attendance to placement notices.
- **[edge-swarm](https://github.com/MSR327/edge-swarm)**: runs one LLM across several small devices by splitting its layers, with automatic device discovery, KV caching and gRPC streaming.

## 🎮 Reinforcement learning

- **[AlphaGO_ClashRoyale](https://github.com/MSR327/AlphaGO_ClashRoyale)**: a long-term project to build an agent that plays Clash Royale from the screen. Match recording works and I'm on perception now. It can't play yet.
- **B.Tech thesis**: a car in CARLA that drives from camera, LiDAR and voice commands, using a 142K-parameter multimodal transformer trained with PPO.

## 🌱 Open source

<!-- oss:start -->
**1 merged · 4 in review**

| Project | Contribution | Status |
|---|---|---|
| [Gymnasium](https://github.com/Farama-Foundation/Gymnasium) | [Type fixes across the built-in environments](https://github.com/Farama-Foundation/Gymnasium/pull/1958) | ✅ Merged |
| [Gymnasium](https://github.com/Farama-Foundation/Gymnasium) | [`step(actions=...)` crash on vector environments](https://github.com/Farama-Foundation/Gymnasium/pull/1961) | 👀 In review |
| [Gymnasium](https://github.com/Farama-Foundation/Gymnasium) | [Type warnings on custom reset bounds](https://github.com/Farama-Foundation/Gymnasium/pull/1962) | 👀 In review |
| [HighwayEnv](https://github.com/Farama-Foundation/HighwayEnv) | [Merge rewards follow the lane count](https://github.com/Farama-Foundation/HighwayEnv/pull/890) | 👀 In review |
| [HighwayEnv](https://github.com/Farama-Foundation/HighwayEnv) | [Lane 0 and ego vehicle handling](https://github.com/Farama-Foundation/HighwayEnv/pull/891) | 👀 In review |
<!-- oss:end -->

## 🧰 Also built

- **[Arigatho](https://github.com/MSR327/Arigatho)**: 3,000+ placement test questions from 200+ companies on a [searchable site](https://msr327.github.io/Arigatho/), updated daily with an LLM.
- **[Trading simulator](https://github.com/MSR327/Temporal-Financial-Market-Analytics-Platform)**: stocks and crypto on TimescaleDB, with market, limit and stop-loss orders.
- **[Codeforces Lockout](https://github.com/MSR327/Codeforces-Lockout-Platform)**: race friends on the same problems, with live rankings.
- **[KGP OPD](https://github.com/MSR327/kgp-opd)** books a campus hospital slot the moment booking opens, and **[contest-clock](https://github.com/MSR327/contest-clock)** puts coding contests on one calendar.

**Tools I use:** Python, C++, SQL, MATLAB/Simulink · PyTorch, Transformers, MCP, CARLA · FastAPI, gRPC, PostgreSQL, Docker

**Competitive programming:** Codeforces Pupil (max 1376) · CodeChef (max 1584)

## 👾 My year, as an agent sees it

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/agent-dark.svg">
  <img src="assets/agent-light.svg" alt="An agent collecting my contributions from the last year" width="100%">
</picture>

<sub>Redrawn daily by a GitHub Action in this repo.</sub>
