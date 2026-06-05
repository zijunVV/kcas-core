# KCAS V3 Input and Output Templates

## User Input Worksheet

```markdown
# KCAS Allocation Request

Asset:
Asset type:
Ticker, if public:
Country / market:
Primary exposure:
Investment horizon:
Investor profile:
Portfolio context:
Current position:
Available capital / attention / resources:
Main allocation question:

Materials provided:
- Financials / filings:
- Product or operating metrics:
- Valuation / asking price:
- Peer or alternative set:
- Capital-flow data:
- Customer / retention data:
- Management or founder notes:
- Market / industry sources:

Constraints:
- Avoid short-term price prediction:
- Separate asset quality from investment attractiveness:
- Explicitly consider opportunity cost:
- Focus on long-term compounding:
```

## Minimum Prompt

```markdown
Use $knowledge-capital-investing to analyze [Asset] with KCAS V3.
Separate asset quality from investment attractiveness, assess portfolio role, and compare opportunity cost.
```

## Full Prompt

```markdown
Use $knowledge-capital-investing to analyze [Asset] with KCAS V3.

Asset type: [public company / startup / SaaS / acquisition / creator business / real estate / other]
Investment horizon: [3-5 years / 5-10 years / permanent capital]
Portfolio context: [current holdings, cash level, risk tolerance]
Main question: Should capital, time, attention, or resources be allocated here versus alternatives?

Please include:
- Nine-dimension KCAS scorecard.
- Separate Asset Quality Score and Investment Attractiveness Score.
- Final Allocation Score.
- Portfolio Role Analysis.
- Exposure Classification.
- Opportunity Cost Ranking versus peers, cash, indexes, and alternatives.
- Knowledge Capital Deep Dive.
- Compounding Potential and Reflexivity.
- Devil's Advocate with at least seven failure reasons.
- Monitoring Dashboard with leading and lagging indicators.

Do not predict short-term prices or guarantee returns.
```

## Full Output Template

```markdown
# Capital Allocation Analysis: [Asset]

## 1. Executive Summary

[Explain what the asset is, why it matters, asset quality, today's attractiveness, portfolio role, opportunity cost, and final decision.]

Data Caveat:
- [State missing or stale data explicitly.]

## 2. Asset Quality vs Investment Attractiveness

Asset Quality Score: x.xx/10

Investment Attractiveness Score: x.xx/10

Final Allocation Score: x.xx/10

Core distinction:
- Asset quality:
- Today's attractiveness:
- Allocation implication:

## 3. KCAS Scorecard

| Dimension | Score | Weight | Weighted Score | Key Reason |
|---|---:|---:|---:|---|
| Macro Environment | x/10 | 8% | x.xx | ... |
| Industry Structure & Cycle | x/10 | 12% | x.xx | ... |
| Business Quality | x/10 | 15% | x.xx | ... |
| Knowledge Capital | x/10 | 15% | x.xx | ... |
| Compounding Potential | x/10 | 15% | x.xx | ... |
| Valuation | x/10 | 12% | x.xx | ... |
| Capital Flow | x/10 | 8% | x.xx | ... |
| Market Sentiment | x/10 | 5% | x.xx | ... |
| Reflexivity | x/10 | 10% | x.xx | ... |

## 4. Dimension Analysis

### Macro Environment

Score: x/10

Facts:
- ...

Interpretations:
- ...

Assumptions:
- ...

Bull Case:
- ...

Bear Case:
- ...

Key Uncertainty:
- ...

[Repeat the same structure for all nine dimensions.]

## 5. Knowledge Capital Deep Dive

| Knowledge Moat | Score | Evidence | Durability | Replicability | Contribution to Future Compounding |
|---|---:|---|---|---|---|
| Data Moat | x/10 | ... | ... | ... | ... |
| Workflow Moat | x/10 | ... | ... | ... | ... |
| Network Moat | x/10 | ... | ... | ... | ... |
| Talent Moat | x/10 | ... | ... | ... | ... |
| Learning Loop | x/10 | ... | ... | ... | ... |
| Ecosystem Moat | x/10 | ... | ... | ... | ... |

Most difficult asset to replicate:
- ...

Replication timeline estimate:
- ...

Knowledge asset creating future cash flow:
- ...

## 6. Compounding Potential

Compounding Potential Score: x/10

Classification: Exceptional Compounder / Strong Compounder / Moderate Compounder / Weak Compounder / Non-Compounder

Revenue Compounding:
- ...

Profit Compounding:
- ...

Knowledge Compounding:
- ...

Learning Compounding:
- ...

Capital Allocation Compounding:
- ...

Customer Retention:
- ...

Pricing Power Expansion:
- ...

Will this asset become stronger with time?
- ...

## 7. Reflexivity Analysis

Reflexivity Score: x/10

Classification: Weak Reflexivity / Moderate Reflexivity / Strong Reflexivity / Extreme Reflexivity

Reflexive Flywheel:
- ...

Can rising success attract more customers, talent, capital, partners, or distribution?
- ...

## 8. Portfolio Role Analysis

Portfolio Role: Core Holding / Satellite Position / Speculative Position / Watchlist / Avoid

Why:
- ...

Primary Exposure: AI Infrastructure / AI Software / Data Platforms / Semiconductors / Cloud / Cybersecurity / Healthcare / Consumer / Industrial / Energy / Creator Economy / Digital Assets / Other

Position sizing implication:
- ...

## 9. Opportunity Cost Analysis

What would an investor choose instead?
- ...

Opportunity Cost Ranking:

1. ...
2. ...
3. ...
4. Cash
5. Index funds

Why this asset ranks where it does:
- ...

## 10. Investment Thesis

Knowledge Capital:
- ...

Competitive Advantage:
- ...

Cash Flow:
- ...

Compounding:
- ...

Capital Allocation:
- ...

## 11. Risk Thesis

Macro Risk:
- ...

Industry Risk:
- ...

Asset / Company Risk:
- ...

Valuation Risk:
- ...

Opportunity Cost Risk:
- ...

Capital Loss / Resource Loss:
- ...

## 12. Devil's Advocate

- ...
- ...
- ...
- ...
- ...
- ...
- ...

Disconfirming evidence to search for:
- ...

## 13. What Must Be True

- ...
- ...
- ...
- ...
- ...

## 14. Monitoring Dashboard

Positive Triggers:
- ...

Negative Triggers:
- ...

Leading Indicators:
- ...

Lagging Indicators:
- ...

## 15. Final Decision

Decision: Exceptional Opportunity / High Conviction / Research Further / Watchlist / Avoid

Why:
- ...

Evidence that would change the conclusion:
- ...

What should be monitored next:
- ...

What would make capital move elsewhere:
- ...
```
