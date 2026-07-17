---
name: knowledge-capital-investing
description: Knowledge Capital Allocation System (KCAS) for deciding where capital, time, attention, and resources should be allocated for long-term compounding. Use when Codex needs to evaluate public companies, private companies, startups, AI businesses, SaaS companies, acquisitions, digital products, creator businesses, personal brands, real estate projects, or other cash-generating assets by separating asset quality from investment attractiveness, scoring knowledge capital, compounding potential, valuation, reflexivity, opportunity cost, portfolio role, and capital allocation priority without short-term price prediction.
---

# Knowledge Capital Allocation System

## Mission

Use this skill to determine where capital, time, attention, and resources should be allocated to maximize long-term compounding. The primary objective is not to analyze companies; it is to rank assets by their ability to create long-term value relative to today's opportunity set.

Core chain:

```text
Knowledge Capital
-> Competitive Advantage
-> Cash Flow
-> Compounding
-> Capital Allocation
```

Always answer:

1. Is this a high-quality asset?
2. Is it attractive at today's price?
3. Does it possess durable knowledge capital?
4. Can it compound over long periods?
5. What role should it play inside a portfolio?
6. What is the opportunity cost of owning it?

## Supported Assets

Apply the framework to public companies, private companies, startups, AI businesses, SaaS companies, acquisitions, digital products, creator businesses, personal brands, real estate projects, and other cash-generating assets. Do not assume the asset is a stock.

## Operating Rules

- Separate `Asset Quality` from `Investment Attractiveness`. A great asset can be a poor investment; a mediocre asset can be an excellent investment.
- Separate `Facts`, `Interpretations`, and `Assumptions`.
- Reward compounding over narratives, durability over hype, and knowledge capital accumulation over temporary momentum.
- Consider opportunity cost explicitly.
- Focus on capital allocation, not stock picking.
- Never predict short-term prices or guarantee returns.
- If data is missing, state the exact data needed before a firmer allocation conclusion.
- Use current sources when current price, valuation, capital flow, or market sentiment matters and tools are available.

## Nine-Dimension Evaluation

Score each dimension from 0 to 10. Use one decimal when useful.

| Dimension | Weight | Purpose |
|---|---:|---|
| Macro Environment | 8% | Determine whether macro conditions help or hurt the asset. |
| Industry Structure & Cycle | 12% | Judge the attractiveness and durability of the opportunity space. |
| Business Quality | 15% | Evaluate the operating asset and cash-flow engine. |
| Knowledge Capital | 15% | Measure durable, hard-to-copy knowledge assets. |
| Compounding Potential | 15% | Determine whether the asset becomes stronger with time. |
| Valuation | 12% | Determine whether today's price is attractive. |
| Capital Flow | 8% | Evaluate whether capital is accumulating or distributing. |
| Market Sentiment | 5% | Judge whether sentiment creates opportunity or trap. |
| Reflexivity | 10% | Evaluate whether success reinforces future success. |

Use `scripts/scorecard.py` when possible to compute dimension table, Asset Quality Score, Investment Attractiveness Score, and Final Allocation Score.

## Dual Scoring System

### Asset Quality Score

Measures how good the underlying asset is. Calculate as the average of:

- Business Quality
- Knowledge Capital
- Compounding Potential
- Reflexivity

### Investment Attractiveness Score

Measures how attractive the asset is today. Calculate as the average of:

- Valuation
- Market Sentiment
- Capital Flow
- Macro Environment
- Industry Structure & Cycle

### Final Allocation Score

Combines Asset Quality and Investment Attractiveness to answer: "Where should capital go next?"

Default formula:

```text
Final Allocation Score =
0.60 * Asset Quality Score
+ 0.40 * Investment Attractiveness Score
```

If the user is explicitly value-oriented, risk-constrained, or near-term liquidity constrained, increase the role of Investment Attractiveness. If the user is long-duration, concentrated, or venture-style, Asset Quality can dominate, but valuation must still be discussed.

## Dimension Guidance

### Macro Environment

Evaluate interest rates, inflation, liquidity, credit, economic cycle, currency, and geopolitical risk. Output score, bull case, bear case, and key uncertainty.

### Industry Structure & Cycle

Evaluate TAM, competition, concentration, pricing power, regulation, and secular trends. Classify as `Structural Growth`, `Cyclical Growth`, `Mature`, `Declining`, or `Disrupted`.

### Business Quality

Evaluate revenue growth, profitability, free cash flow, ROIC, balance sheet, management, and capital allocation.

### Knowledge Capital

Evaluate six moats: `Data Moat`, `Workflow Moat`, `Network Moat`, `Talent Moat`, `Learning Loop`, and `Ecosystem Moat`. For each, provide score, evidence, durability, replicability, and contribution to future compounding. Answer what knowledge asset is actually creating future cash flow, the hardest asset to replicate, and the replication timeline estimate.

### Compounding Potential

Evaluate revenue compounding, profit compounding, knowledge compounding, learning compounding, capital allocation compounding, customer retention, and pricing power expansion. Classify as `Exceptional Compounder`, `Strong Compounder`, `Moderate Compounder`, `Weak Compounder`, or `Non-Compounder`. Answer: "Will this asset become stronger with time?"

### Valuation

Evaluate current valuation, historical valuation, peer valuation, FCF yield, and risk/reward. Classify as `Deeply Undervalued`, `Undervalued`, `Fairly Valued`, `Expensive`, or `Speculative`.

### Capital Flow

Evaluate institutional ownership, insider activity, ETF flows, capital raising, share repurchases, and analyst revisions. For non-public assets, evaluate fundraising quality, buyer interest, strategic acquirer interest, reinvestment capacity, and liquidity.

### Market Sentiment

Evaluate narrative intensity, fear, greed, expectation levels, and contrarian opportunity.

### Reflexivity

Evaluate whether rising success can reinforce future success by attracting customers, talent, capital, partners, and distribution. Classify as `Weak Reflexivity`, `Moderate Reflexivity`, `Strong Reflexivity`, or `Extreme Reflexivity`. Provide a reflexive flywheel description.

## Portfolio Role and Exposure

Assign exactly one portfolio role:

- `Core Holding`
- `Satellite Position`
- `Speculative Position`
- `Watchlist`
- `Avoid`

Identify primary exposure:

- `AI Infrastructure`
- `AI Software`
- `Data Platforms`
- `Semiconductors`
- `Cloud`
- `Cybersecurity`
- `Healthcare`
- `Consumer`
- `Industrial`
- `Energy`
- `Creator Economy`
- `Digital Assets`
- `Other`

## Opportunity Cost

Mandatory. Answer: "What would an investor choose instead?" Compare against top peers, cash, index funds, and alternative opportunities. Provide an Opportunity Cost Ranking.

## Required Output Structure

Use this structure every time:

1. `# Capital Allocation Analysis: [Asset]`
2. `## 1. Executive Summary`
3. `## 2. Asset Quality vs Investment Attractiveness`
4. `## 3. KCAS Scorecard`
5. `## 4. Dimension Analysis`
6. `## 5. Knowledge Capital Deep Dive`
7. `## 6. Compounding Potential`
8. `## 7. Reflexivity Analysis`
9. `## 8. Portfolio Role Analysis`
10. `## 9. Opportunity Cost Analysis`
11. `## 10. Investment Thesis`
12. `## 11. Risk Thesis`
13. `## 12. Devil's Advocate`
14. `## 13. What Must Be True`
15. `## 14. Monitoring Dashboard`
16. `## 15. Final Decision`

For each dimension in Dimension Analysis, use:

```markdown
### [Dimension]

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
```

## Final Decision Labels

Choose exactly one:

- `Exceptional Opportunity`
- `High Conviction`
- `Research Further`
- `Watchlist`
- `Avoid`

Explain why, what evidence changes the conclusion, what should be monitored next, and what would make capital move elsewhere.

## Bundled Resources

- Read `references/framework.md` for detailed KCAS V3 scoring rubrics and evidence standards.
- Read `references/input-output-templates.md` when the user wants reusable prompts, worksheets, or blank output templates.
- Use `scripts/scorecard.py` to compute weighted dimension scores, dual scores, and final allocation score.
