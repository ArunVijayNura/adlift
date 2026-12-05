# 1 · Problem

← [Back to overview](../README.md) · Next: [Discovery →](02-discovery.md)

## The one-line problem

> **Small advertisers on self-serve ads platforms quit before they see value, and the platform finds out only after the spend has stopped.**

## Context

Self-serve ads platforms let any business create campaigns without a salesperson. Most of these advertisers are small: a dentist, a Shopify store, an indie app developer. They make up most of the accounts and a meaningful share of revenue, but almost none of them get a human account manager.

They decide whether ads "work" within their first few weeks. If they can't see results, they pause and rarely come back.

## What the data shows

From a cohort of 4,000 sign-ups ([synthetic data](#about-the-data), built to match patterns that are widely discussed publicly):

| Signal | Number |
|---|---|
| Sign-ups that reach **4 weeks of steady spend** | **41%** |
| Advertisers who spend once but **don't last 4 weeks** | **32%** of first spenders |
| Monthly churn among established advertisers | **12%** |
| Share of monthly spend lost to churn | **~10%** |
| Churn **without** vs **with** conversion tracking | **20% vs 7%** |
| Spenders who set up conversion tracking | **53%** (only **40%** of local businesses) |

The last two rows are the key insight. **Advertisers who can't see conversions can't see value, so they leave.**

## Why now

- **Retention is cheaper than acquisition.** Each churned advertiser has already cost sign-up incentives, review time and onboarding support.
- **The signals already exist.** Spend trend, ad disapprovals, login frequency and tracking status are all logged today. Nobody turns them into action.
- **Account managers are expensive.** They can only cover the largest accounts, so the long tail needs automated help.

## Who has the problem

| User | Pain |
|---|---|
| **Small advertiser** | "I spent money and don't know if it worked." |
| **Account-management lead** | "My team has 40 calls a week. I don't know which accounts to call." |
| **Lifecycle / CRM marketer** | "Every at-risk advertiser gets the same generic email." |
| **Ads business leadership** | "Revenue leaks out of the long tail and we only see it in the monthly report." |

## Goal

**Reduce 30-day churn among established small advertisers by 20% (12% → ~10%) within two quarters, without adding headcount.**

## Out of scope

- Acquiring new advertisers (top of the funnel)
- Large, sales-managed accounts that already have dedicated support
- Changing ad auction or pricing mechanics

## About the data

Real advertiser data isn't public. The numbers here come from the project's [synthetic generator](../src/adlift/data.py), whose assumptions are written in the code. Treat them as a realistic illustration of the problem's shape, not as facts about any real platform.
