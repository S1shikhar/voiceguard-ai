# VoiceGuard AI — Project Submission

**Problem Number & Title:** Problem 4 — AI Voice Agent Safety & Invariant Verification  
**Candidate Name:** Shikhar Shukla
**Institution & Roll Identifier:** VIT Bhopal University | 23BCE11064  
**GitHub Repository Link:** https://github.com/S1shikhar/voiceguard-ai  
**Target Commit Hash:** Refer to the final submission commit on GitHub.

## 1. Problem Definition

AI voice agents handle large volumes of customer conversations. Unsafe responses, requests for sensitive credentials, misleading financial guarantees, and high-pressure language can create risks for users and organizations.

VoiceGuard AI addresses the challenge of continuously auditing AI voice-agent conversations and identifying potentially unsafe behavior.

The project is a prototype for the Yubi Engineering Campus Challenge, Problem 4: AI Voice Agent Safety & Invariant Verification.

## 2. Solution Approach and Use Case

VoiceGuard AI uses a hybrid detection approach combining deterministic rule-based checks and machine-learning text classification.

A user can submit a conversation transcript through a web dashboard. The system analyzes the transcript, identifies potential violations, assigns severity levels, and produces an audit report.

The prototype checks for:
- Potential financial return guarantees.
- Requests for passwords, OTPs, or PINs.
- High-pressure sales language.
- Other potentially unsafe language patterns learned by the classifier.

These are prototype categories and are not official Yubi policy definitions.

## 3. User Interface

The Streamlit dashboard allows users to:
- Paste a conversation transcript.
- Run a safety audit.
- View machine-learning predictions and confidence scores.
- Inspect detected violations and supporting evidence.
- View previous audit records.

## 4. Architecture and Technical Approach

The system uses Python and consists of:

- **Streamlit dashboard:** Provides the user interface.
- **FastAPI backend:** Accepts audit requests and returns structured results.
- **Rule-based engine:** Detects predefined safety concerns using pattern matching.
- **Machine-learning engine:** Classifies conversation text into safety categories.
- **Hybrid audit engine:** Combines detection results and determines whether human review is required.
- **Storage layer:** Maintains audit records while applying transcript-redaction safeguards.

## 5. Invariants, Concurrency and Edge Cases

The prototype follows these safety principles:

- Critical credential requests must be surfaced for review.
- Rule-based findings must retain their category, severity, and evidence.
- Empty transcripts must not be treated as successful safety audits.
- API failures and request timeouts must be handled.
- Stored audit records must not retain unredacted sensitive transcript content.
- Machine-learning predictions must not be treated as definitive proof of safety.

The application was tested using concurrent API requests.

## 6. Empirical Benchmarks

A local load test was performed with 1,000 requests and 20 concurrent workers.

| Metric | Result |
|---|---:|
| Total requests | 1,000 |
| Successful requests | 1,000 |
| Failed requests | 0 |
| Success rate | 100% |
| Total execution time | 12.705 seconds |
| Average latency | 0.2506 seconds |
| Median latency | 0.0907 seconds |
| 95th percentile latency | 1.2355 seconds |
| Throughput | 78.71 requests/second |

These measurements were obtained in a local development environment. They are preliminary and do not establish production capacity for 100,000 daily calls.

Automated testing completed with 23 passing tests and one non-fatal deprecation warning.

## 7. Trade-offs and Scalability Limitations

Rule-based detection is explainable and predictable but may miss unfamiliar or indirectly worded violations.

Machine-learning detection can identify broader language patterns but may produce false positives or false negatives. Its confidence score is not a calibrated probability.

Production deployment would require larger representative datasets, policy-specific validation, monitoring, security hardening, and burst-load testing.

Human review remains necessary for safety decisions.

## 8. AI Assistance Audit Log

ChatGPT was used as a development assistant for project planning, code explanations, debugging guidance, test design, and documentation.

Generated suggestions were reviewed and tested during implementation. Benchmark values in this submission come from the project's local test execution rather than estimated production results.