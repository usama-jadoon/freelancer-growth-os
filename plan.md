# Marketplace Intelligence AI

## Master Plan

> **Vision:** Build an AI-powered Marketplace Intelligence platform that
> helps freelancers and agencies make better business decisions through
> research, positioning, optimisation, and market intelligence. The
> platform **does not** hack or manipulate marketplace algorithms. It
> follows platform policies and focuses on automation, analysis, and
> actionable insights.

------------------------------------------------------------------------

# Core Principles

## Goals

-   Automate market research.
-   Analyse publicly available marketplace information.
-   Analyse the user's own profile, gigs, and proposals.
-   Generate AI-powered recommendations.
-   Detect market trends and opportunities.
-   Reduce hours of manual research to minutes.

## Non-Goals

-   No ranking manipulation.
-   No fake reviews.
-   No fake engagement.
-   No algorithm exploitation.
-   No platform policy violations.

------------------------------------------------------------------------

# Product Architecture

``` text
Marketplace Intelligence AI

├── Core Platform
│
├── Marketplace Intelligence Engine
│   ├── Fiverr
│   ├── Upwork
│   ├── Freelancer
│   ├── PeoplePerHour
│   ├── Contra
│   └── LinkedIn Services
│
├── AI Recommendation Engine
├── Analytics Engine
├── Trend Engine
├── Report Engine
├── User Workspace
└── API
```

------------------------------------------------------------------------

# Core Modules

## 1. Keyword Intelligence

Features: - Keyword discovery - Long-tail keywords - Buyer intent -
Keyword clustering - Competition estimation - Demand estimation -
Related services - SEO suggestions

Output: - Opportunity score - Difficulty score - Recommended positioning

------------------------------------------------------------------------

## 2. Competitor Intelligence

Analyse: - Titles - Descriptions - Packages - Pricing - FAQs - Reviews -
Portfolio - Frequently used keywords

Output: - Market summary - Keyword frequency - Service comparison -
Competitive insights

------------------------------------------------------------------------

## 3. Gap & Opportunity Finder

Identify: - Services everyone offers - Services few people offer -
High-demand/low-competition opportunities

Output: - Opportunity score - Suggested new services - Differentiation
ideas

------------------------------------------------------------------------

## 4. Pricing Intelligence

Analyse: - Minimum pricing - Average pricing - Premium pricing - Package
comparison

Output: - Suggested pricing strategy - Upsell ideas

------------------------------------------------------------------------

## 5. Gig Builder

Generate: - SEO title - Description - FAQs - Tags - Packages - Thumbnail
ideas - Banner ideas - Video script

------------------------------------------------------------------------

## 6. Profile Optimiser

Analyse: - Title - Overview - Skills - Portfolio - Experience -
Certifications

Output: - Missing keywords - Improvement suggestions - Profile score

------------------------------------------------------------------------

## 7. Proposal Intelligence

Analyse: - Client history - Budget - Requirements - Competition

Generate: - Personalised proposal - Risk score - Win probability -
Suggested strategy

------------------------------------------------------------------------

## 8. Opportunity Finder

Daily market analysis: - Trending skills - Growing niches - Falling
demand - Emerging technologies

Examples: - AI Agents - Claude Code - MCP - n8n - Google Workspace -
Email Deliverability

------------------------------------------------------------------------

## 9. Review Intelligence

Analyse reviews to identify: - Common complaints - Customer
expectations - Missing services - Competitive advantages

------------------------------------------------------------------------

## 10. Portfolio Optimiser

Recommend: - Case studies - Screenshots - Before/after examples - Demo
videos - Testimonials - Project ideas

------------------------------------------------------------------------

## 11. Personal Brand Analyzer

Evaluate: - Marketplace profiles - LinkedIn - Website - GitHub -
Branding consistency

Generate: - Trust score - Authority score - Brand improvement
suggestions

------------------------------------------------------------------------

## 12. Trend Intelligence

Track: - New technologies - Demand shifts - Seasonal trends - Market
growth - Service popularity

------------------------------------------------------------------------

## 13. Learning Roadmap

Generate personalised learning plans based on market demand.

Example: 1. n8n 2. MCP 3. Claude Code 4. AI Agents 5. LangGraph

------------------------------------------------------------------------

## 14. Weekly Growth Report

Summarise: - Keyword changes - Competition - Opportunities - Suggested
services - Profile improvements - Proposal performance

------------------------------------------------------------------------

# AI Recommendation Engine

Inputs: - Keywords - Competition - Pricing - Trends - Profile quality -
Proposal performance

Outputs: - Opportunity score - Profitability score - Competition score -
Final recommendation

------------------------------------------------------------------------

# Dashboard

Widgets: - Growth Score - Profile Score - Opportunity Score - Keyword
Health - Proposal Win Rate - Competition Index - Weekly Insights

------------------------------------------------------------------------

# Technology Stack

## Frontend

-   Next.js
-   React
-   Tailwind CSS
-   shadcn/ui

## Backend

-   FastAPI (Python) or NestJS (Node.js)

## Database

-   PostgreSQL
-   pgvector

## AI

-   OpenAI
-   Anthropic
-   Gemini
-   Local models

## Automation

-   Background jobs
-   Scheduler
-   Playwright (only where compliant with platform policies)

## Infrastructure

-   Docker
-   Object Storage
-   Redis (optional)
-   ClickHouse (future analytics)

------------------------------------------------------------------------

# Future SaaS Features

-   Team workspaces
-   Agency mode
-   White-label reports
-   API access
-   Browser extension
-   AI chat assistant
-   Client dashboards
-   Marketplace comparison
-   Watchlists
-   Notifications

------------------------------------------------------------------------

# Guiding Principles

The platform exists to help users make smarter business decisions
through: - Research automation - Market intelligence - AI insights -
Better positioning - Better pricing - Better proposals - Better service
packaging

It never attempts to manipulate rankings or bypass marketplace rules.

------------------------------------------------------------------------

# V1 Scope

1.  Keyword Intelligence
2.  Competitor Intelligence
3.  Gap & Opportunity Finder
4.  Gig/Profile Optimiser
5.  Proposal Intelligence

These five modules provide a strong foundation for a standalone SaaS
product.

## GSTACK REVIEW REPORT

| Review | Trigger | Why | Runs | Status | Findings |
|--------|---------|-----|------|--------|----------|
| CEO Review | `/plan-ceo-review` | Scope & strategy | 0 | — | — |
| Codex Review | `/codex review` | Independent 2nd opinion | 0 | — | — |
| Eng Review | `/plan-eng-review` | Architecture & tests (required) | 1 | clean | 3 issues, 1 critical gaps |
| Design Review | `/plan-design-review` | UI/UX gaps | 0 | — | — |
| DX Review | `/plan-devex-review` | Developer experience gaps | 0 | — | — |

- **VERDICT:** CLEARED — Eng Review passed. Ready to implement.

NO UNRESOLVED DECISIONS
