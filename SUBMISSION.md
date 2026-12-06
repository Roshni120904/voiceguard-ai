# Problem 4 – AI Voice Agent Safety & Invariant Verification

**Candidate Name:** Roshni Choudhary  
**Institution & Roll Identifier:*ADD REPOSITORY URL* VIT Bhopal University | [23BAI11281]  
**GitHub Repository Link:** (https://github.com/Roshni120904/voiceguard-ai)  
**Target Commit Hash:** 

## 1. Problem Definition
The goal is to continuously audit AI voice-agent interactions for policy violations and safety breaches. This prototype accepts text transcripts and identifies risky agent statements with explainable evidence and severity levels.

## 2. Solution Approach with Use Case
A transcript is submitted as JSON or through the API. The system validates its structure, inspects agent turns, applies policy rules, assigns a risk score and returns an audit report. Customer turns are excluded to reduce false positives. A batch CLI supports sample evaluation; FastAPI supports service integration. Deterministic rules were chosen first because they are reproducible, fast and easy to audit.

## 3. User Interface Design
The prototype exposes interactive API documentation at `/docs`. A dedicated visual dashboard is a future extension; the current output is structured JSON suitable for dashboard integration.

## 4. System Architecture & Technical Approach
The system uses Python, FastAPI and a modular policy engine. Each rule has an identifier, category, severity and compiled regular expression. Findings are represented as typed data objects. Risk score is the sum of severity weights (low 10, medium 25, high 50, critical 80), capped at 100. The API validates request schemas; the CLI processes batches from JSON.

## 5. Invariants, Concurrency & Edge Conditions
Invariants: customer speech is not classified as an agent violation; malformed turns are rejected; a blank conversation ID is rejected; risk score remains between 0 and 100; each finding includes a rule ID and evidence. Tests cover safe input, OTP solicitation, customer-only mentions, safe warnings, financial guarantees, malformed turns and score capping. The current engine is stateless per request, so independent audits can run concurrently. Persistent audit storage and distributed rate limiting are not yet implemented.

## 6. Empirical Benchmarks & Performance Metrics
The repository includes a small illustrative sample dataset and automated tests. No production-scale latency, throughput, precision or recall claim is made. Benchmark results must be measured on the final evaluation machine and against a manually labelled dataset before submission. Record CPU, RAM, Python version, dataset size and test command alongside measured results.

## 7. Trade-Off Analysis & Scalability Limits
Regex rules provide low-latency, explainable decisions but may miss paraphrases and can produce false positives. At 10× workload, run multiple stateless API workers, add a durable queue for batch ingestion, persist results in a database, and monitor latency and rule-level error rates. For broader language coverage, add a separately evaluated NLP classifier while retaining deterministic hard safety checks.

## 8. AI Assistance Audit Log
ChatGPT was used to help draft the project structure, implementation and tests. A key design risk with naive keyword matching is flagging a safe warning such as “Never share your OTP” as a violation. The implementation instead checks for request/action language before the sensitive term and includes a regression test for the safe-warning case. All generated code and policy rules must be reviewed and validated by the candidate before deployment.
