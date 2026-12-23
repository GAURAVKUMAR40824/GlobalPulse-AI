# GlobalPulse AI — Project Charter

## Business problem
Decision-makers need a consistent way to compare countries and understand how economic, social, energy, and environmental indicators change over time.

## Primary users
- Data analysts preparing country and regional performance reports.
- Data scientists exploring drivers, patterns, and predictive signals.
- Business / policy stakeholders consuming an executive dashboard.

## Phase 1 deliverables
1. A defined business question and measurable outputs.
2. A version-controlled project structure.
3. A normalized indicator data contract.
4. A reproducible Python environment.
5. A documented source and data-quality plan.

## Core analytical questions
- How have selected indicators changed over time by country and region?
- Which countries are improving or deteriorating fastest?
- How strongly are economic, energy, demographic, and climate indicators associated?
- Can a baseline model forecast a selected indicator or classify elevated risk?

## Success criteria
- Data rows have valid country codes, years, indicator codes, and numeric values.
- Missingness and duplicates are quantified and documented.
- SQL and Python produce reproducible summary metrics.
- Dashboard metrics reconcile with the curated analytical dataset.
- Model evaluation uses a time-aware split where forecasting is attempted.

## Scope guardrails
This is an educational portfolio project, not an official policy or investment decision system. Correlation will not be presented as causation.
