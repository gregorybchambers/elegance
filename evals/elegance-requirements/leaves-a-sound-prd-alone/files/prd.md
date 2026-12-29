# PRD: warn before a certificate expires

**Owner:** Sam Okafor, platform lead · **Status:** Approved by Sam, Dec 15, 2026

## Problem
Our public sites use 14 TLS certificates that someone must renew by hand. Two of them expired this year. Each took a customer site down, for 3 hours in May and 5 hours in October, because the only reminder went to a person who had changed teams.

## Goals
| Goal | Measure | Today | Target |
|---|---|---|---|
| G1. No site goes down because a certificate expired | Outages caused by an expired certificate, per year | 2 | 0 |

Sam reviews the measure in each quarterly incident review.

## Requirements
| # | Requirement | Serves | Done when |
|---|---|---|---|
| R1 | The on-call engineer is told once at 30, once at 14 and once at 3 days before the certificate served by any site on the platform team's public site list expires, or at the next check if one of those days is missed | G1 | Test certificates 30, 14 and 3 days from expiry each produce one alert, naming the site and the expiry date, to whoever is on call that day. With the check stopped on day 14 and running again on day 13, the alert goes out once on day 13 |
| R2 | Alerts for a site stop once the site serves the renewed certificate | G1 | Issuing a new test certificate without installing it does not stop the alerts; installing it does |
| R3 | If any listed site's certificate goes unchecked for 24 hours, the on-call engineer is told | G1 | Stopping the check for 24 hours produces an alert, and so does blocking it from one test site |

## Constraints
- Alerts go through PagerDuty, the only on-call channel the company supports.
- The public site list already exists and holds the sites behind all 14 certificates. The platform team adds every new site to it before launch (launch checklist, step 2).

## Left out
- Automatic renewal. Their three issuers offer no renewal API (checked with each in December). Bring back when one does.
- Certificates on internal tools. None has caused an outage. Bring back if one does.

## Open questions
None. Sam and the on-call group agreed the 30, 14 and 3 day warnings on Dec 14.
