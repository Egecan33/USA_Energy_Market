---
type: report
title: Form EIA-930 Instructions Hourly and Daily Balancing Authority Operations Report, Data Format and Transmittal
publisher: U.S. Energy Information Administration
year: 2026
url: https://www.eia.gov/survey/form/eia_930/instructions.pdf
importance: core
fulltext: true
pillars:
- data-analytics
- grid-fundamentals
tags:
- pillar/data-analytics
- pillar/grid-fundamentals
signal: 3
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

U.S. [[Energy Information Administration]] (2026). *[[Hourly and Daily Balancing Authority Operations Report|Form EIA-930]] Instructions: Hourly and Daily Balancing Authority Operations Report, Data Format and Transmittal*.

[Source](https://www.eia.gov/survey/form/eia_930/instructions.pdf)

## Summary

These are the filing instructions for [[Hourly and Daily Balancing Authority Operations Report|Form EIA-930]], the source of hourly US grid data. Every [[Balancing Authority|balancing authority]] in the contiguous United States on [[North American Electric Reliability Corporation|NERC]]'s Compliance Registry must file, and all of it is public. There are two files. The same-day file carries only total demand and is due within 60 minutes of the end of each hour. The daily file is due by 7:00 a.m. Eastern and carries the [[Short-Term Load Forecast|day-ahead demand forecast]] for today, yesterday's demand, [[Net Generation|net generation]] in total and by energy source, and total net flow over tie lines. Flows with each neighbor arrive a day later than that, and demand by sub-region can take up to a month.

Most of the document defines what the numbers mean. Demand plus net outflow is expected to equal net generation in every hour. Electricity used to charge batteries or [[Pumped Storage Hydropower|pumped storage]] is taken out of demand and counted as negative generation, with a fallback code, DS, for filers that cannot separate it. Solar and wind with built-in batteries have their own codes.

The data are meant to follow physics and not contracts. A generator counts where it physically sits, whoever owns or dispatches it, and pseudo-ties and dynamic schedules are ignored unless the balancing authorities involved agree on another consistent method and tell [[Energy Information Administration|EIA]].

EIA expects revisions. Filers send best estimates on time and correct them within three days or once actual data exist, and they fix errors above 10 MWh within 30 days. Bad values should be left blank, not reported as zero.

## Question

What must each US [[Balancing Authority|balancing authority]] report on [[Hourly and Daily Balancing Authority Operations Report|Form EIA-930]], by when, and how are demand, [[Net Generation|net generation]], storage and tie line flow defined?

## Method

Official survey instructions from the [[Energy Information Administration|US Energy Information Administration]], 10 pages: legal basis, deadlines, file layout, data codes, two worked storage examples and data quality rules. The form shows an expiration date of July 31, 2029 and no issue date. It is a rule document with no analysis or data.

## Findings

- Filing is mandatory for every entity in the contiguous United States listed as a [[Balancing Authority|balancing authority]] in [[North American Electric Reliability Corporation|NERC]]'s Compliance Registry. Failure to respond can bring a civil penalty of up to $13,273 per day for each violation (p.2). [[Midcontinent Independent System Operator|MISO]]'s data come as one joint submission, and all reported information is public. (p. 1)
  > Compliance Registry as a balancing authority must submit information as required by this data collection.
- The same-day file is due each hour, within 60 minutes of the end of the operating hour, with a voluntary 30-minute option. It holds only total actual demand and time stamps (p.3). Balancing authorities that only have generation do not file it. (p. 1)
  > Same-day files are to be submitted hourly, no later than within 60 minutes of the end of the operating hour.
- The daily file, due by 7:00 a.m. Eastern, mixes dates. It carries the day-ahead forecast for today, made yesterday, and yesterday's demand, [[Net Generation|net generation]] (total and by source) and total tie line flow. Flow with each neighbor is from two days earlier, and sub-region demand comes when available, within one month of the operating day. (p. 4)
  > Two-days-prior-to-today’s hourly net metered tie line flow with each directly, physically connected balancing authority
- The three totals are tied by one identity: demand plus net metered tie line flow is expected to equal net generation in every hour. Positive flow means electricity leaving the balancing authority and negative flow means electricity entering it (p.5). (p. 9)
  > the sum of demand and net metered tie line flow is expected to equal net generation
- Electricity known to charge storage is not demand. It should be excluded from actual demand and entered as a negative contribution to net generation. Filers that cannot do this report the charging energy separately under the data type DS. (p. 5)
  > electricity from the system that is known to be used to store energy should be excluded from demand (D) and included as a negative contribution to net generation (NG).
- [[Energy Information Administration|EIA]]'s worked example has 20 MWh of solar output, 3 MWh of it charging a separate battery, 12 MWh of load and 5 MWh exported. The standard report is net generation 17, demand 12, flow 5, solar 20 and battery -3. A filer that cannot separate storage may report demand 15, net generation 20 and DS 3. Both balance, but demand differs by 25% (the percentage is this reader's calculation). (p. 8)
  > Net generation (NG) should be reported as 17 MWh (20 MWh generated minus 3 MWh used for energy storage)
- There are 15 energy source codes. Solar and wind with integrated batteries (SNB, WNB) are separate from plants without them (SUN, WND), and batteries, [[Pumped Storage Hydropower|pumped storage]] and other storage have their own codes. For a solar plant with an integrated battery, the SNB value is net of charging: 17 MWh in EIA's second example, not 20 (p.8). (p. 6)
  > SNB - solar with integrated [[Battery Energy Storage System|battery storage]]
- Some fuel detail is blurred by rule. If an energy source has three or fewer generators and tariffs or agreements require masking, output goes to the other category. Pumped storage may be combined with conventional hydro when the two cannot be told apart. [[Dual-Fuel Capability|Dual-fuel]] plants use the actual fuel if known and otherwise the primary fuel. (p. 6)
  > In cases where there are three or fewer generators in an energy source category, and tariffs or other agreements require this information to be masked, use the “other” category
- [[Hourly and Daily Balancing Authority Operations Report|EIA-930]] aims to show physical operations and not commercial ones. A generator or load is counted in the balancing authority whose tie lines surround it, whoever owns, dispatches or supplies it. Pseudo-ties and dynamic schedules are to be ignored. (p. 9)
  > Ownership and dispatch are irrelevant to the determination of what is associated with a balancing authority.
- The physical rule has an exception. Where it is not possible or practical to exclude all dynamic transfers, the balancing authorities affected must agree on a consistent way to report generation, demand and interchange, and any such agreement should be communicated to EIA. A user cannot see from the data alone where this applies (reader's inference). (p. 10)
  > to reach an agreement with their counterparts on a consistent reporting of generation, demand, and interchange.
- First values may be estimates. Filers that lack final data by the deadline send best estimates and correct them within three days or as soon as actual data exist. Unexpected errors above 10 MWh in any hour should be corrected within 30 days, or on a timeline agreed with EIA (p.9). (p. 8)
  > best estimates on schedule and correct the data with a resubmission within 3 days or as soon as the actual data is available.
- A blank and a zero mean different things. Filers are told to leave anomalous values blank, such as false zeros and very large numbers, replace them as soon as possible, and never report a zero unless it is valid. (p. 9)
  > Do not report zeros for any energy values unless they are valid zeros.
- The demand forecast is whatever day-ahead forecast the balancing authority already makes in the normal course of business. One that has no forecast comparable to demand as EIA defines it does not have to create one, so forecast methods can differ between filers (reader's inference). (p. 9)
  > Please report the [[Short-Term Load Forecast|day-ahead demand forecast]] generated in the normal course of business.
- [[Demand Response|Demand response]] does not count as generation. Load resources that act as generation by agreeing to cut load for payment should be left out of reported net generation. (p. 5)
  > Load resources acting as “generation” by agreeing to reduce load in exchange for financial compensation should not be included in the reported net generation.
- Values are hourly integrated megawatts, rounded to whole numbers and labeled by the hour's end, with UTC time stamps next to local-time columns. The file has 25 hour fields: the 25th is used only on the November clock change, and hour 24 is blank on the March change (p.7). (p. 3)
  > Report all data as hourly integrated values in megawatts by [[Hour-Ending Convention|hour ending]] time.

## Mental Models

- **Demand plus net outflow equals [[Net Generation|net generation]]:** This identity is the first check on any [[Balancing Authority|balancing authority]] hour in [[Hourly and Daily Balancing Authority Operations Report|EIA-930]]. When it fails, the likely places to look, given these rules, are a pending revision, a blank value, storage reported in another way or an agreement on dynamic transfers (the list is this reader's reading of the rules).
- **Draw the line at the meters:** Everything inside a balancing authority's metered tie lines belongs to it, and everything outside does not, whatever the contracts say. A plant owned by one balancing authority and sitting inside another's boundary shows up in the second one's generation. There is one addition: load served through a filer's system that sits in no other balancing authority counts as that filer's demand.
- **Charging is negative supply, not new demand:** EIA-930 puts storage on the supply side in both directions, positive when it discharges more than it charges and negative when it charges more. As storage grows, net generation dips in charging hours while reported demand does not rise.

## Limitations

- The document says what filers should report. It gives no evidence on how well they comply, how often data are revised or how many use the DS fallback.
- Several rules apply only to the extent possible. Sums by source, sub-region and neighbor may differ from totals if the filer explains the method.
- Sub-region demand is required only from filers that already calculate it within a month in the normal course of business, so coverage is uneven.
- The document covers what is sent to [[Energy Information Administration|EIA]]. It does not say how EIA checks, fills in or publishes the values.
- No issue date is printed. The form's expiration date is July 31, 2029, and its examples use dates in 2015 and 2017.
- The code DR appears once in the date example on p.7 but is not defined anywhere. The defined storage code is DS, so DR looks like a leftover or an error.
- All 10 pages were read.

## Implications

- Do not add battery charging back to demand unless the filer uses the DS method, and check which method applies before comparing demand between balancing authorities.
- Store the retrieval time with each [[Hourly and Daily Balancing Authority Operations Report|EIA-930]] value, because the first figure for an hour can be an estimate that is replaced within days or weeks.
- Treat blanks as missing and zeros as real when cleaning the data, since this is what filers are told to report.
- Expect gaps against [[Regional Transmission Organization|RTO]] market data that follow contracts, pseudo-ties or dynamic schedules, and do not read them as errors in EIA-930.
- For intraday work, rely only on total demand from this form; under these instructions generation by source comes the next morning.

## Concepts

- [[Hourly and Daily Balancing Authority Operations Report]]
- [[Balancing Authority]]
- [[Net Generation]]
- [[Total Interchange]]
- [[Directly Interconnected Balancing Authority]]
- [[Short-Term Load Forecast]]
- [[Battery Energy Storage System]]
- [[Pumped Storage Hydropower]]
- [[Hybrid Power Plant]]
- [[Demand Response]]
- [[Data Vintage]]
- Dynamic Transfer
