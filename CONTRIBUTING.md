# Contributing

Thank you for improving PhaseLock.

## Contribution principles
- Preserve model- and tool-agnostic behaviour.
- Do not weaken the mandatory audit, phase anatomy, human-gate, tracker, evidence or context-reset requirements.
- Clearly label mandatory requirements versus optional industry-standard recommendations.
- Prefer concrete, testable language over vague guidance.
- Avoid vendor-specific assumptions in core documents.
- Put vendor-specific translation in `agents/adapters/`.
- Do not claim support for a tool's native instruction mechanism without checking its current conventions.

## Before opening a change
1. Explain the problem and intended outcome.
2. Identify affected core documents, templates and adapters.
3. Update examples and validation checks where relevant.
4. Update `CHANGELOG.md`.
5. Run `python scripts/validate_framework.py`.
6. Review for contradictions and duplicated sources of truth.

## Pull request expectations
- Summary and motivation.
- Behavioural impact.
- Backward compatibility / migration notes.
- Tests or validation evidence.
- Documentation updates.
- Any changed assumptions or limitations.

## Governance
Changes to the universal contract, mandatory phase anatomy or tracker schema are major changes and require explicit discussion. Adapters must never weaken the canonical standard.
