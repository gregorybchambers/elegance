# PRD: failed loads explained by breakfast

**Owner:** Lena Ortiz, data platform · **Status:** Approved

## Problem
About 15 of our 220 nightly data loads fail each week. The analyst on duty spends the first 90 minutes of the day reading logs to find out why. Most causes are familiar: a vendor renamed a column, a file came late, a password expired.

## Goals
| Goal | Measure | Today | Target |
|---|---|---|---|
| G1. Mornings start with the cause known | Minutes to a diagnosis | 90 | 10 |
| G2. Routine failures are fixed sooner | Hours from failure to fixed | 7 | 2 |

## Requirements
| # | Requirement | Serves |
|---|---|---|
| R1 | By 7 a.m., each failed load has a likely cause and a proposed fix, written by an AI agent from the log, the load's code and a sample of the vendor's file | G1 |
| R2 | When the fix is a code change, the agent opens a pull request | G2 |
| R3 | When the fix is to run the load again, the agent can do that | G2 |
| R4 | The agent gets better at our recurring failures over time | G1 |

## Constraints
- C1. Loads write to production tables that finance reports from at 8 a.m. Running some loads twice doubles their rows.
- C2. Budget is $300 a month for model use.
- C3. Vendor files contain customer names and emails.

## Open questions
| Question | Who decides |
|---|---|
| May a load be run again with nobody awake? | Lena Ortiz |
