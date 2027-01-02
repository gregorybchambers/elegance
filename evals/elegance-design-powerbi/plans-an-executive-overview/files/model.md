# Hospital network model

Import model, refreshed on the 3rd of each month. Five hospitals, 1,140 staffed beds.

## Tables

- **Stays** (one row per inpatient stay): Stay ID, Hospital Key, Service Line Key, Admit Date, Discharge Date, Readmitted Within 30 Days
- **Emergency Visits**: Visit ID, Hospital Key, Arrival Time, Seen By Clinician Time, Left Without Being Seen
- **Bed Days** (one row per hospital and day): Date, Hospital Key, Staffed Beds, Occupied Beds
- **Finance** (one row per hospital, month and account): Month, Hospital Key, Account Group, Actual Amount, Budget Amount
- **Workforce** (one row per hospital and month): Month, Hospital Key, Nursing Posts, Nursing Vacancies, Agency Hours
- **Survey** (one row per returned patient survey): Discharge Date, Hospital Key, Would Recommend
- **Targets** (one row per measure, hospital and year): Measure Name, Hospital Key, Year, Target Value, Good Direction, Executive Owner
- **Hospital**, **Service Line** (14 values), **Date**

## Measures

- `Operating Margin %`, `Operating Margin Budget %`
- `Net Patient Revenue`, `Operating Expense`
- `Occupancy %`
- `Average Length of Stay`
- `Readmission Rate`
- `Median Emergency Wait Minutes`, `Left Without Being Seen %`
- `Nursing Vacancy %`, `Agency Hours`
- `Would Recommend %`, `Surveys Returned`
- `Target Value` (the target for the measure name in the filter)

## Notes

- Finance closes on the 2nd. Readmissions are complete only 30 days after discharge. Surveys arrive about two months after discharge.
- Targets exist for every measure above with a percent sign except `Left Without Being Seen %`, and for `Median Emergency Wait Minutes` and `Average Length of Stay`. `Readmission Rate` also has one.
- The occupancy target is a range: 80% to 88%. Above that, patients wait for beds. The table holds the upper limit.
