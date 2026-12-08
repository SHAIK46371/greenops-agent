# Architecture

GitHub shows the diagram below as a picture. Redraw it as a group in draw.io for the slides and save it as `docs/architecture.png`.

```mermaid
flowchart TD
    DEV[Developer opens a pull request] --> WF[GitHub Actions: greenops.yml]
    WF --> LOOP

    subgraph AGENT[GreenOps-Agent]
        LOOP[Agent loop<br/>agent/review.py] <--> LLM[Language model<br/>OpenAI API, or Ollama locally]
        LOOP --> T1[Tool: get_pr_diff]
        LOOP --> T2[Tool: get_carbon_intensity]
        LOOP --> T3[Tool: post_review]
        LOOP --> T4[Tool: propose_job_decision]
        T4 --> POL{Policy check<br/>agent/policy.py}
    end

    T1 --> GH[(GitHub API)]
    T2 --> API[(NESO Carbon Intensity API)]
    T3 --> PRC[Review comment on the pull request<br/>signed as AI]

    POL -- urgent label, clean grid,<br/>or waited 12 hours --> RUN[Start heavy-job.yml]
    POL -- grid above 200 gCO2/kWh --> HOLD[Label carbon-deferred<br/>and explain why]
    HOLD --> TIMER[release.yml every 30 minutes]
    TIMER --> POL
    HUMAN[Person adds urgent label] --> POL

    RUN --> MEAS[Training job measured with CodeCarbon]
    MEAS --> REPORT[Energy and CO2 posted on the pull request]
```

## Inputs, logic, tools, outputs

| Part | Detail |
| --- | --- |
| Inputs | The pull request diff, its labels, the live grid reading and forecast |
| Model logic | A system prompt that limits the review to compute waste, and a loop of at most 8 turns |
| Tools the model can call | Read the diff, read the grid, post one review, propose a job decision |
| Guardrail | A fixed policy function makes the final decision and records when it overrides the AI |
| Outputs | One AI-signed review comment, a label, a hold or start comment, a measured job report |
| What it cannot do | Merge, push, delete, or change code |
