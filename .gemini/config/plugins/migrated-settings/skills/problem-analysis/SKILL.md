---
name: problem-analysis
description: Diagnose why a problem occurred, recommend a solution, and identify the material risks of adopting it. Use when the user asks for causes, a proposed fix, and potential risks, or explicitly requests this skill.
---

# Problem Analysis

Use the three sections below. Scale the detail to the stakes and available evidence.

## Causes

- Define the observed problem and the expected outcome. Use available evidence to explain how the likely cause produced the symptom, and distinguish immediate triggers from contributing conditions when useful.
- Label inferences and unresolved hypotheses. If several explanations are plausible, suggest the check that would best distinguish them.

## Proposed solution

- Recommend a concrete course of action that addresses the best-supported cause and fits the user's constraints. Explain why it should work and how to verify the result.
- If key evidence is missing, state the assumption behind the recommendation and identify a reversible first step when practical.
- Implement the solution only when the user also requests implementation.

## Potential risks

- List material risks of the recommendation in priority order. For each, describe what could go wrong, the likely impact, and a practical mitigation.
- State likelihood or uncertainty when it affects the decision and the available evidence supports the assessment. Call out any risk that could change the recommendation.
