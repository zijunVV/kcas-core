# KCAS Core

> *A framework for judging whether any asset — a public company, a private startup, or an AI product — deserves long-term capital, scored across nine dimensions of quality and investment attractiveness.*
>
> Part of the four-part **Knowledge Capital Ecosystem** — a journey from asset observer to allocator to creator: **evaluate** (Core) → **research** (Research) → **allocate** (Portfolio) → **create** (KCAB OS).

Knowledge Capital Allocation System Core

KCAS Core is the evaluation engine behind the Knowledge Capital Ecosystem.

It evaluates assets through the lenses of:

- Knowledge Capital
- Compounding
- Reflexivity
- Capital Allocation
- Opportunity Cost

## What is KCAS Core?

KCAS Core is a general asset evaluation engine. It complements specialized stock screeners, portfolio tools, and startup evaluation frameworks rather than replacing them.

Its purpose is to answer:

```text
Is this a high-quality asset?
```

and

```text
Does this asset deserve long-term capital allocation?
```

## Supported Asset Types

KCAS Core can evaluate:

- Public companies
- Private companies
- Startups
- SaaS businesses
- AI products
- Digital products
- Creator businesses
- Personal brands
- Communities
- Acquisition targets
- Other knowledge-capital assets

The framework should not assume the asset is a stock.

## Relationship to Knowledge Capital Ecosystem

Knowledge Capital Ecosystem

```text
KCAS Core
-> evaluates assets

KCAS Research
-> researches assets

KCAS Portfolio
-> allocates capital

KCAB OS
-> creates assets
```

KCAS Core is the shared evaluation engine.

## Evaluation Framework

### 1. Macro Environment

Evaluate how interest rates, inflation, liquidity, credit conditions, currency, and geopolitical risk affect the asset.

### 2. Industry Structure & Cycle

Evaluate TAM, competition, concentration, pricing power, regulation, and long-term secular trends.

### 3. Business Quality

Evaluate revenue quality, profitability, free cash flow, ROIC, balance sheet, management, and capital allocation.

### 4. Knowledge Capital

Evaluate:

- Data Moat
- Workflow Moat
- Network Moat
- Talent Moat
- Learning Loop
- Ecosystem Moat

### 5. Compounding Potential

Evaluate whether the asset becomes stronger over time through revenue, profit, knowledge, learning, and capital allocation compounding.

### 6. Valuation

Evaluate current valuation, historical valuation, peer valuation, FCF yield, and risk/reward.

### 7. Capital Flow

Evaluate ownership, insider activity, capital raising, repurchases, analyst revisions, and capital movement.

### 8. Market Sentiment

Evaluate narrative intensity, fear, greed, expectations, and contrarian opportunity.

### 9. Reflexivity

Evaluate whether success attracts more customers, talent, capital, partners, and distribution.

## Dual Score System

### Asset Quality Score

Measures:

How good the underlying asset is.

### Investment Attractiveness Score

Measures:

How attractive the asset is today.

### Final Allocation Score

Combines both perspectives.

## Core Outputs

KCAS Core generates:

- Asset Quality Score
- Investment Attractiveness Score
- Final Allocation Score
- Knowledge Capital Analysis
- Compounding Potential Analysis
- Reflexivity Analysis
- Opportunity Cost Analysis

## Knowledge Capital Philosophy

Knowledge Capital includes:

- Data
- Workflow Ownership
- Networks
- Talent
- Learning Loops
- Ecosystems

The framework assumes:

The most valuable assets are those that accumulate knowledge capital and convert it into cash flow.

## Folder Structure

```text
kcas-core/
├── README.md
├── LICENSE
├── SKILL.md
├── agents/
│   └── openai.yaml
├── assets/
│   └── example-input.json
├── references/
│   ├── framework.md
│   └── input-output-templates.md
└── scripts/
    └── scorecard.py
```

## Installation

Manual installation:

```bash
mkdir -p ~/.codex/skills
cp -R kcas-core ~/.codex/skills/kcas-core
```

If the skill does not appear automatically:

Restart Codex.

GitHub installation:

```bash
git clone https://github.com/<your-username>/kcas-core.git
cp -R kcas-core ~/.codex/skills/kcas-core
```

## Usage Examples

### Public Company

```markdown
Use $kcas-core to analyze NVIDIA.
```

### Startup

```markdown
Use $kcas-core to analyze Anthropic.
```

### Digital Product

```markdown
Use $kcas-core to analyze a Notion template business.
```

### Personal Brand

```markdown
Use $kcas-core to analyze a creator business.
```

## Design Principles

KCAS Core prioritizes:

- Knowledge capital accumulation
- Long-term compounding
- Durable moats
- Reflexivity
- Capital allocation quality

KCAS Core is designed to limit:

- Short-term price prediction
- Narrative chasing
- Unsupported speculation
- Pure momentum investing

## Disclaimer

KCAS Core is a research and decision-support framework.

It does not provide financial, legal, tax, business, or investment advice.
