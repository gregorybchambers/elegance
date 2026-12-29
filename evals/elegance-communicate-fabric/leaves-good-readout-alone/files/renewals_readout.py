# Fabric notebook source

# PARAMETERS CELL ********************

as_of = "2026-12-11"

# MARKDOWN ********************

# # Enterprise renewals are on track at 94%; counter Contoso's 12% discount ask at 8% by Dec 18
# As of Dec 11, 94% of the contract value due in FY27 Q2 (October to December) has renewed, against a goal of 92%. One account is still unsigned: Contoso asks for a 12% discount, and policy allows up to 10%. Priya Shah decides; the regional VPs need do nothing.
#
# | Decision | Options | Recommendation | Owner | Due | Status |
# |---|---|---|---|---|---|
# | Contoso discount | Approve 12% as an exception; counter at 8%; decline | Counter at 8% | Priya Shah | Dec 18 | Open |
# | FY27 Q3 renewal goal | Keep 92%; raise to 94% | Keep 92% | Priya Shah | Dec 4 | Decided: keep 92% |

# CELL ********************

import sempy.fabric as fabric
fabric.evaluate_measure(
    "Renewals model",
    "Renewal Rate %",
    filters={"Date[Fiscal Quarter]": ["FY27 Q2"], "Snapshot[As Of Date]": [as_of]},
)

# CELL OUTPUT ********************

#    Renewal Rate %
# 0            0.94

# MARKDOWN ********************

# ## Contoso is the only enterprise renewal not yet signed
# Observed (Renewals model and account notes, Dec 11): Contoso's $1.1M contract, due Dec 31, is the only one due this quarter that is unsigned. Contoso shared a competing quote on Dec 8. Three accounts of similar size asked for 10% to 15% this year, and all three renewed at 8%.
# Inferred: the 12% ask is an answer to that quote, and 8% is likely to be accepted. Three accounts are few, so this could be wrong.

# MARKDOWN ********************

# ## Definitions
# Renewal Rate %: renewed contract value / contract value due in the quarter, Renewals model.
