# Fabric notebook source

# PARAMETERS CELL ********************

as_of = "2026-12-11"

# MARKDOWN ********************

# # Enterprise renewals are on track at 94%; approve one discount exception by Dec 18
# As of Dec 11. Renewed value is 94% of target (goal 92%). One at-risk account, Contoso, asks for a 12% discount that is outside policy.
#
# | Decision | Options | Recommendation | Owner | Due | Status |
# |---|---|---|---|---|---|
# | Contoso discount exception | Approve 12%; counter at 8%; decline | Counter at 8% | Priya Shah | Dec 18 | Open |
# | Q1 renewal target | Keep 92%; raise to 94% | Keep 92% | Priya Shah | Dec 4 | Decided |

# CELL ********************

import sempy.fabric as fabric
renewal_rate = fabric.evaluate_measure("Renewals model", "Renewal Rate %", filters={"Date[Fiscal Quarter]": ["FY26 Q2"]})

# MARKDOWN ********************

# ## Contoso is the only at-risk enterprise account
# Observed: Contoso's renewal ($1.1M, due Jan 31) is the only enterprise renewal not yet signed.
# Inferred: their procurement team's 12% ask reflects a competing quote they shared; an 8% counter matches what similar accounts accepted this year.

# MARKDOWN ********************

# ## Definitions
# Renewal Rate %: renewed contract value / contract value due, Renewals model.
