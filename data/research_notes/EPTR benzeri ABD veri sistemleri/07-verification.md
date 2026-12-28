# Verification of notes 00 to 06

State of knowledge as of 2026-11-01. Tests ran about 19:55 to 20:30 UTC (14:55 to 15:30 EST). **This file overrides notes 00 to 06 wherever they differ.** A reference such as `02:463` means file 02, line 463.

Evidence tags:
- **[P]** primary source read directly in this pass: statute, tariff, manual, operator page or file.
- **[L]** my own live read-only request in this pass.
- **[S]** secondary: client code, vendor text, press, or an operator page seen only through a search-result summary.

Only [P] and [L] count as confirmed. A claim that rests on [S] alone sits under Could not confirm and counts as refuted until someone reads the primary text.

Test conditions. These limit everything below.
- **Same network as the note writers.** `caiso.com` and `nyiso.com` fail at DNS, `*.ercot.com` returns 403, and SPP's data hosts time out. I have no US vantage point, so nothing here proves how those hosts behave from a US address.
- **Tools.** A hook blocks WebFetch in this session, so HTTP went through Python in the context-mode tools, from this same network. Client string: `Mozilla/5.0 (compatible; kb-endpoint-audit/1.0)`.
- **Search.** WebSearch worked until the shared 200-call session limit ran out partway through. I then stopped, as the tool instructed, and used no reader, proxy or archive. Everything search supplied is tagged [S].
- **Access.** I registered nowhere, logged in nowhere, sent no credentials and no email address, and used no key. `gridstatus` hard-codes a PJM key in `pjm.py` line 1349. I did not use it, and it should stay out of any Tideseed product.

**Result.** Of 40 claims: 26 confirmed, 10 corrected, 4 not confirmed. 523 distinct URLs probed. The six changes that matter most for the report:

1. **Named, MW-level unit availability is public in the US.** The notes say EAK has no unit-level match outside ERCOT's D+60 file. ERCOT's NP1-346-ER (D+3), CAISO's outage report and EIA's `NUC_STATUS` (same morning on weekdays, daily since 2007) all carry it. See claims 33 and 34.
2. **ISO-NE's whole CSV catalogue works from Turkey.** It needs one cookie from a public page, not a login. Note 06 lists it as refused. See claim 8.
3. **Grid Status's terms bar competing use.** Note 06 could not read them and called the aggregator possibly "the only practical route". Under the terms of 2026-04-02 the hosted data cannot sit under a competing Tideseed product. See claim 37.
4. **`gridstatus` 0.37.0 from PyPI cannot reach MISO's keyed gateway.** The certificate fix exists only on `main`. See the items after claim 40.
5. **Open MCP servers for ISO data exist.** They are thin and new, but "none found" is wrong. See claim 38.
6. **Two free federal price sources are thinner than described.** EIA's Wholesale Portal files stop at 2025-06-24, and EIA's ICE files have no Texas hub. See claims 14 and 40.

## Confirmed

26 claims. Dates are the date of the source or test.

Turkish anchors for the rows below: a PJM, EIA or ERCOT key does the job of EPİAŞ's TGT login. Masked offers (rows 20 to 24) correspond to `dam-bid` and `dam-offer`, though EPTR publishes no offer by plant. Uplift (row 35) is Fark Tutarı in spirit, and FTRs have no Turkish equivalent. EIA-930 (row 12) is the nearest thing to `rt-gen`, `rt-cons` and `load-plan`. MISO's open JSON (row 3) resembles EPTR's anonymous `dashboard/*` feeds. EQR (claim 28) carries priced `bi-*` İkili Anlaşma trades, which EPTR shows only as volumes.

| # | Claim, where | What I found | Tag |
|---|---|---|---|
| 1 | PJM's API needs a free key and a PJM tools account. Non-members email `accountmanager@pjm.com` confirming internal use. 600 connections a minute for members, 6 for non-members, 50,000 rows a call (01:70, 01:73) | All match the [API Guide](https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf) and [Data Miner page](https://www.pjm.com/markets-and-operations/etools/data-miner-2), fetched 2026-11-01. `gridstatus` 0.37.0 raises `ValueError` with no key (`pjm.py` line 114). Arithmetic rerun: 6 × 50,000 = 300,000 rows a minute; 14,098 buses × 288 intervals = 4,060,224 rows (corrected 2026-12-28 from 14,099, which counted the header row); 13.5 minutes for one 5-minute day, as a non-member | [P] |
| 2 | Non-members may not republish PJM data. Associate Membership costs $2,500 a year, Full $5,000 (01:641 to 01:645) | [Terms §1](https://www.pjm.com/-/media/DotCom/etools/edatafeed/data-license-agreement-edata-feed-data-miner-2.pdf): "non-members are specifically prohibited from republishing data". [M33 rev. 21](https://www.pjm.com/-/media/DotCom/documents/manuals/m33.pdf), effective 2026-04-22, gives both fees. The wording conflict note 01 flags is real: Terms §1 allows "commercial purposes", while the page says "internal use only". Read it as no redistribution without membership | [P] |
| 3 | MISO's data broker is retired. Feeds are JSON at `public-api.misoenergy.org` since 2025-12-12, with a once-a-minute courtesy limit (01:262 to 01:272) | [Notice](https://www.misoenergy.org/markets-and-operations/rtdataapis/): "As of December 12, 2025, these data feeds are available in JSON format only". The old URL returns 200 with `{"error": "no data", ...}`, 91 bytes. `FuelMix`, `GetLmpConsolidatedTable`, `RealTimeTotalLoad` and the outage feed all return 200 JSON with no key | [P], [L] |
| 4 | MISO Data Exchange is free with a subscription key: 100 calls a minute, 24,000 a day, refreshed DA about 18:45 GMT and RT about 08:45 GMT, and outside the US only by IP whitelist (01:281 to 01:299) | All match [KA-01489](https://help.misoenergy.org/knowledgebase/article/KA-01489/en-us), including "We do not provide global access otherwise". With a CA store that holds GlobalSign Root R46, both hosts return 403 from `Microsoft-Azure-Application-Gateway/v2`, with no key sent | [P], [L] |
| 5 | MISO paused removing market reports from its site, while its FAQ still says they will go (01:864) | [Market Reports page](https://www.misoenergy.org/markets-and-operations/real-time--market-data/market-reports/): "MISO is pausing its previously announced plan to discontinue posting". KA-01489: "will eventually discontinue". Neither text is dated | [P] |
| 6 | ERCOT restricts all non-US traffic. API limit 30 requests a minute, 1,000 files a download (02:21, 02:40, 02:79) | [Known Limitations](https://developer.ercot.com/applications/pubapi/known-limits/), heading "Geographic Rate Limiting": "Currently, regions outside the United States of America are restricted". 19 of 19 ERCOT hosts and paths returned 403. `developer.ercot.com` returned 200 on 14 of 14 | [P], [L] |
| 7 | SPP is file-first: no documented public REST API, programmatic access by FTP, and commercial use needs written permission (02:21, 02:113, 02:125 to 02:134) | [Public Data Access v3](https://www.spp.org/Documents/28853/SPP%20Public%20Data%20Access%2020230707.pdf): "Programmatic (API) access to public data is via FTP". [Interfaces guide](https://www.spp.org/media/2598/spp-system-interfaces-stakeholder-reference-guide.pdf): Public Reports "UI, sFTP". [Data Guide v36](https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip), dated 2026-09-17, lists a Portal and an FTP path per report. [Terms](https://www.spp.org/terms-conditions/): "Any commercial use of these materials requires prior, express written authorization". Portal, Transoutage and map hosts timed out, and TCP to `pubftp.spp.org` on 21, 22 and 443 timed out. No login attempted | [P], [L] |
| 9 | ISO-NE Web Services needs an approved login (04:143 to 04:145) | Anonymous call returns 401. [Page](https://www.iso-ne.com/participate/support/web-services-data): apply through "Requests to Access Software and Systems" | [P], [L] |
| 12 | EIA's API needs a free key. Six-month EIA-930 CSVs and bulk files need none. `EBA` is older than 7 days (05:22, 05:48, 05:50, 05:62) | `api.eia.gov/v2/`: 403 `API_KEY_MISSING`. `EIA930_BALANCE_2026_Jul_Dec.csv`: 200, last modified 2026-11-01 15:42 GMT. [Manifest](https://www.eia.gov/opendata/bulk/manifest.txt): 29 datasets, `EBA` titled "U.S. Electric System Operating Data (Older Than 7 Days)", updated 2026-11-01T05:03:40-05:00 | [L] |
| 13 | EPA's CAM API needs a key, and hourly data arrives by quarterly report. CFTC's API needs no token (05:28, 05:30, 05:373, 05:382) | `api.epa.gov/easey/camd-services/bulk-files`: 403 `API_KEY_MISSING`. [40 CFR 75.64](https://www.law.cornell.edu/cfr/text/40/75.64): "within 30 days following the end of each calendar quarter". CFTC `72hh-3qpy`: 200 with no token, latest report date 2026-10-27 | [P], [L] |
| 15 | SPP's RTO West went live and WEIS ended on 2026-04-01 (02:648) | [WEIS page](https://www.spp.org/western-services/weis/): "discontinued as part of SPP's RTO expansion, effective April 1, 2026". EIA's reference table shows `SWPW` activated and `WACM`, `WAUW` retired that day | [P] |
| 16 | ERCOT's RTC+B went live on 2025-12-05 (02:614) | [Release Notes](https://developer.ercot.com/applications/pubapi/relnotes/): "2025-R11 Dec 05, 2025 Production implementation of Real-Time Co-optimization Plus Batteries (RTC+B)". [Deprecation Notices](https://developer.ercot.com/applications/pubapi/deprecation-notices/): last run for December 4 data on 12/6/2025 | [P] |
| 18 | FERC accepted ISO-NE's prompt capacity market, effective 2026-03-31 (04:245, tagged [S] there) | [194 FERC ¶ 61,249, ER26-925-000](https://www.iso-ne.com/static-assets/documents/100033/er26-925-000.pdf), issued 2026-03-30. Upgrade the tag to [P]. The order says "approximately one month before" the period, so use that rather than 04's "four weeks" | [P] |
| 19 | PJM splits regulation into RegUp and RegDn on 2026-12-01, moved from 2026-10-01, with Data Miner release 26.12 (01:878, 01:879) | [FAQ](https://www.pjm.com/-/media/DotCom/markets-ops/ancillary/regulation-redesign-phase-2-faqs.pdf): "The new go-live date is Dec. 1, 2026". [Release notes](https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-miner-2-release-notes.aspx): train 10.1.2026, production 12.1.2026, 4 new feeds, 2 enhancements | [P] |
| 20 | MISO releases offers at exactly 90 days (01:685) | `20260803_da_co.zip`: 200, `Last-Modified` 2026-11-01 07:04:44 GMT. 2026-08-03 + 90 days = 2026-11-01. `20260804_da_co.zip`: 404 | [L] |
| 21 | PJM releases offers at four months, masked (01:685) | [Data Availability](https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-availability): FERC "requires that PJM post all supply offers on a four month delay. These offers are masked" | [P] |
| 22 | NYISO releases bids three months later with no names, trackable over time (04:369, 04:376) | [MST 6.3](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf), document published 2026-10-29: "three months after the Bids are submitted". This proves the rule, not the file: the bid files remain unseen | [P] |
| 24 | SPP releases offers at 90 days (02:110) | Data Guide v36: "Published 90 days after OD". Prefix `1_` marks an offer and `0_` a bid on the RCode. I read the guide by HTTP range requests on the ZIP, so the 72.9 MB file was not downloaded | [P] |
| 27 | EIA-923 monthly came out on 2026-10-23 for August 2026 (05:144, tagged [A] there) | [Live page](https://www.eia.gov/electricity/data/eia923/): same text, next release end of November 2026. [EIA-860M](https://www.eia.gov/electricity/data/eia860m/): released 2026-10-23, next 2026-11-24 | [P] |
| 29 | PJM closes unit output, nodal load, unit outages, capacity commitments, unmasked offers and coordinates (01:653 to 01:660) | [Data Availability](https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-availability) lists each one in those terms | [P] |
| 30 | ERCOT's 60-day Settlement Metered Net Energy, 15-minute and by resource, is the closest US match to UEVM (02:431, 02:465) | [API spec](https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json): `/np3-965-er/60_sced_smne_gen_res`, filter `resourceCode`. [§25.506(c)](https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-506): entity-specific at 60 calendar days, including "actual resource output". A file posted 2026-11-01 covers 2026-09-02. The file itself is unread and its unit unstated. It covers ERCOT only | [P] |
| 31 | ERCOT's COP is a weak KGÜP match: status and limits, no MW plan, 60 days late (02:431, 02:460) | The spec for `/np3-991-ex/60_cop_all_updates` has status, HSL, LSL, emergency limits and ancillary fields, with no MW schedule field. Caveat: the spec's last commit is 2024-02-21, before RTC+B, so 2026 fields are unknown | [P] |
| 32 | No US market publishes a unit-level generation plan before delivery (01:685, 02:537, 03:753, 04:723) | Holds in everything I could read. [MST 4.2.5](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf): "All schedules shall be considered proprietary". ERCOT's rule puts resource data at 60 days. PJM, SPP and ISO-NE texts show offers at a lag and no schedule. MISO's rests on absence from report lists, and CAISO's on [S] only. This is a negative, so it can be disproved by one file | [P] |
| 35 | Uplift is public by named resource, and FTR results by named participant (01:685, 04:428) | ISO-NE `monthlyassetncpc?month=202606`: rows such as `MANCHESTER 10/10A CC`, $5,579.39 real-time credit on 2026-06-01. MISO `20261101_Total_Uplift_by_Resource.xlsx`: 200, modified 2026-11-01 14:19 GMT. PJM `gen_specific_uplift_credit` has a `generator` field. NYISO's tariff requires a Resource-Specific Uplift Report. [PJM's FTR file](https://www.pjm.com/-/media/DotCom/markets-ops/ftr/ftr-auction-results-example.xlsx) has a `Participant` column. I did not reread MISO's FTR file | [P], [L] |
| 36 | `gridstatus` covers nine operators plus EIA through 527 `get_*` methods (06:17, 06:89) | My own `ast` parse of the 0.37.0 sdist: 92 + 67 + 66 + 43 + 41 + 39 + 39 + 35 + 33 + 28 + 22 + 15 + 7 = 527 across 13 classes. That is 535 less 7 on `ISOBase` and 1 on `lmp_config` | [P] |
| 39 | No US operator runs a continuous intraday market, so GİP has no equivalent (01:761, 02:514, 04:692) | The term does not appear in PJM's API Guide, SPP's Interfaces guide or ISO-NE's Attachment D. SPP's Data Guide has one hit, an "Intra-day Reliability Unit Commitment" study, which is not a market. The closest public analogue stays SEEM, a 15-minute platform and not an order book. This is a negative, based on what I read | [P] |

Outside the 40: `eptr2` 1.4.0 uploaded 2026-10-30T16:31 UTC, and both `mapping/path.py` and `mapping/parameters.py` hold 234 keys, matching 00:17 **[P]**. `www.epa.gov/egrid` is still at eGRID2023, page updated 2026-09-21, matching 05:301 **[L]**. EIA's NYMEX table still reads "Futures prices after April 5, 2024, are not available", matching 05:600 **[L]**. BPA's page says "Data at 5-minute increments for years 2007-present", matching 03:498 **[L]**. PUDL's EQR package licence is CC-BY-4.0 **[L]**.

## Corrected

### The 10 corrected claims

**8. ISO-NE's public CSV reports (04:132, 06:130, 06:174).** Note 04 calls them open and leaves cookies untested. Note 06 records a 403 and lists ISO-NE web among hosts that refused. Both are incomplete: the `/transform/csv/` family needs a session cookie from any public page, and no login **[L]**.

| Step | Result |
|---|---|
| Cold `GET /transform/csv/fiveminlmp/current?type=prelim` | 403, `text/html`, 47 bytes, twice |
| `GET /isoexpress/web/reports/pricing` | 200, sets `dtCookie`, `AWSALB`, `AWSALBCORS`, `isox_token` |
| Same session, 7 `/transform/csv/` reports | 7 of 7 returned 200 `text/csv` |

`/static-transform/csv/histRpts/...` needs no cookie and redirects to `/histRpts/...`. `gridstatus` does the same seeding in `isone.py` lines 1116 to 1121. So ISO-NE should come off the refused list at 06:174, and a client should seed a session first. I did not test which cookie carries the permission.

**14. EIA Wholesale Electricity Market Portal (05:186 to 05:190, 05:356, 05:603).** Note 05 treats its flat files as an open question. As of 2026-11-01 they behave as a frozen archive **[L]**:
- `/electricity/wholesalemarkets/` still returns 200 and still says "flat files for bulk download", but its HTML links to no CSV.
- `data.php`, the file list note 05 read from a 2025 snapshot, now redirects to `/electricity/`.
- `csv/pjm_lmp_da_hr_zones_2025.csv` and `csv/ercot_lmp_da_hr_hubs_2025.csv` return 200 with `Last-Modified` 2025-06-24, so they cannot hold later data.
- `csv/pjm_lmp_da_hr_zones_2026.csv` redirects to `/electricity/`, 200, `text/html`, 55,902 bytes.

Do not plan on this as a live federal LMP source. Note 05's soft-404 trap stands: check content type, not status.

**23. ISO-NE's disclosure lag (04:369, 04:393).** The rule and the July sample are right: July 31 to November 1 is 93 days, and July 1 to November 1 is 123. The stated range of 93 to 123 is not general. Attachment D releases on "the first day of the fourth calendar month", and its own example is "January would be released on May 1". Run over every month from 2020 to 2030, the range is **90 to 123 days**: 90 for January 31 in a non-leap year, 123 for example for May 1, July 1 or October 1 **[P]**, arithmetic in code. Schedule on the 1st of the month, not on a day count.

**26. ERCOT's legal schedule (02:435 to 02:442, 02:565, 02:612 onward).** The table stops at D+60, and the timeline omits a 2025 change. [§25.506(d)](https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-506), amended effective 2025-05-28, requires resource-specific forced outage and derate data. Fields: name, seasonal rating, available MW during the outage, effective MW reduction, start, anticipated end, actual end, reason. "Not later than the third business day after a forced outage or forced derate ... ends, ERCOT must post" it **[P]**. Cornell's prior version has only subsections (a) and (b), so this duty is new in that amendment **[P]**. The rest of the table is right: D+2 aggregate, D+3 highest offer with entity name, D+7 at 50 × gas index, D+60 entity-specific.

Note 02's "cadence unconfirmed" for NP1-346-ER (02:565) is also out of date. ERCOT [notice M-C012723-01](https://www.ercot.com/services/comm/mkt_notices/M-C012723-01), dated 2023-01-27, puts posting on the third day after each Operating Day, for outages that began on or continued into that day. The report started 2022-12-09 under NPRR1097 **[S, search summary of an ERCOT page]**. `gridstatus` agrees: "published at ~5am central on the 3rd day after the day of interest" **[S, client code]**. So the practical lag is D+3 while an outage runs, which is tighter than the rule requires.

**28. EQR filing dates (04:318, 04:347, 05:207, 05:448).** Note 04 gives April 30, July 31, October 31, January 31 from the 2024 CFR. Note 05 says the CFR now reads July 31, October 31, January 31, April 30. Both are right about their text, and note 05's reasoning holds. [Order 917 P 64](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm): "we will not implement this change until the new XBRL-CSV system is operational". The rule took effect 2026-05-26, and the [current CFR](https://www.law.cornell.edu/cfr/text/18/35.10b) already shows the later dates **[P]**. So today's deadlines are note 04's, one month after quarter end, until FERC announces the new system.

| Quarter | Days after quarter end, today | Days after, once live | Added |
|---|---:|---:|---:|
| Q1 | 30 | 122 | 92 |
| Q2 | 31 | 123 | 92 |
| Q3 | 31 | 123 | 92 |
| Q4 | 31 | 120 | 89 |

Note 05's "1 to 2 months" (05:448) mixes the filing date with the PUDL mirror: `2026q2` was modified 2026-09-02, 64 days after quarter end. Use one month for FERC and about two for PUDL.

**33. EAK has named unit-level matches (01:782, 02:463, 02:539, 03:755, 04:725).** The notes give system-level data for PJM and MISO, HSL at D+60 for ERCOT, and "No unit availability" for CAISO. PJM, MISO and NYISO stand. The rest is wrong. Note 03 contradicts itself, since its own Card 5 (03:155) describes a report that carries this.

| Source | Unit of account | Available MW | Lag | Tag |
|---|---|---|---|---|
| ERCOT NP1-346-ER | Named resource, with unit code and fuel | Stated directly: `Available MW During Outage` | D+3, only for units in unplanned outage | [P] rule; [S] cadence and columns |
| CAISO Curtailed and Non-Operational Generator reports | Named resource, with ID | `Resource PMAX MW` − `Curtailment MW`, my derivation | Same-morning snapshot about 08:30 PT, plus a prior trade date report | [S] only: client code and a search summary of CAISO's page |
| EIA `NUC_STATUS` bulk file | Each reactor, by EIA plant code | `CAP` − `OUT` | Same morning on weekdays: the file stamped 2026-10-30 08:06 EDT already held 2026-10-30 | [L] |

Working for `NUC_STATUS` [L], from [the bulk file](https://www.eia.gov/opendata/bulk/NUC_STATUS.zip), no key. 107 generator series each for capacity, outage MW and percent, from 2007-01-01. On 2026-10-30:
- US: 100,056.7 − 17,542.627 = 82,514.073 MW available, and 17,542.627 ÷ 100,056.7 = 17.53% out, equal to the published `OUT_PCT.US`.
- The 95 reporting generators sum to 100,056.7 MW capacity and 17,542.6 MW outage, so the national rows are plain sums.
- Oconee 1: 890.0 − 115.7 = 774.3 MW available, 13% out. Clinton 1: 1,107.1 − 11.071 = 1,096.0 MW, 1% out.

[EIA's outage page](https://www.eia.gov/nuclear/outages/) points to the NRC's Power Reactor Status Report for more information. Oconee's 13% and Clinton's 1% fit a formula of capacity × (100 − NRC percent power) ÷ 100, but that formula is my inference. A full cross-check against the NRC file failed when the NRC host began returning 403.

None of these matches EAK's timing. EAK is D-1 and forward-looking, while these report after the fact or on the day. The gap is timing and fleet coverage, not absence.

**34. PMS and "named outages" (03:154, 04:760, 04:779).** Note 03 says "next-day rather than within the hour", and 04:779 says named real-time outages have no US twin. Nothing US is within the hour, so the headline survives. But CAISO runs two reports, not one. Its [outage page](https://www.caiso.com/market-operations/outages/curtailed-and-non-operational-generators) describes a snapshot for the current trade date around 08:30 PT, covering CAISO, BANC, TIDC, LADWP and IID, plus the prior trade date report added 2021-06-18 for the CAISO BA **[S, search summary]**. ERCOT adds D+3 by name, and EIA and NRC add nuclear daily. CAISO also has a webOMS system documented at `developer.caiso.com`, which needs a developer account **[S]**. The right statement is: same-day to D+3 by name in CAISO and ERCOT, aggregate only in PJM, MISO, NYISO, ISO-NE and SPP.

**37. Licence of `gridstatus` and of Grid Status data (06:38, 06:58, 06:179).** BSD-3-Clause for both clients is confirmed **[L]**: GitHub reports it, and the PyPI licence text is the three-clause form, "Copyright 2022 James Max Kanter". It covers code only.

"Data terms could not be read" is out of date. [Terms of Use](https://www.gridstatus.io/legal/terms_of_use.pdf), last updated 2026-04-02 **[P]**:
- §1.1.1: a "non-exclusive, non-sublicensable, and non-transferable license" for "internal use and for the purpose of creating Licensee Materials".
- §1.2 bars use for "the development, provision, or use of a competing service or product", and renting, leasing or selling the Services.
- §4.1: "all Data is an original compilation", and the licensee acknowledges "the Data constitutes trade secrets of Grid Status".
- §4.2: derivative works must be "sufficiently different" that they "cannot be reverse engineered", and must not compete "with the Data or any of Grid Status's services".
- §4.4: attribution such as "Powered by Grid Status".
- Fees come from the order form, and Illinois law governs.

For Tideseed: the hosted API supports internal analysis and sufficiently transformed outputs, not a redistributed US data product, unless an order form says otherwise. This is an engineering reading, not legal advice. It weakens the inference at 06:174 that the aggregator may be the practical route for a team abroad. The open `gridstatus` client is not under these terms, but then each operator's own terms apply. Prices stay unpublished: the [pricing chunk](https://www.gridstatus.io/_mkt-assets/PricingPage-DVvwf1Gi.js) has the free limits of 250 requests and 500,000 rows, and no dollar figure **[L]**.

**38. "No open MCP server for ISO market data" (06:167, 06:559, 06:569 to 06:571, 06:590).** Note 06 could not search and tried exact names only. With search and the GitHub API, open repositories exist **[L]**, all active in 2026:

| Project | Licence | Created, released or pushed | Shape |
|---|---|---|---|
| `pipeworx-io/mcp-pjm`, `mcp-miso`, `mcp-spp` | MIT | 2026-09-25 | Thin bridges into a hosted gateway. `mcp-pjm` needs the user's own PJM key **[S]** |
| `jalcodev/gridhub-mcp` | MIT | 2026-08-28 | Hosted endpoint, 25 zones, sourced from EIA among others |
| `Tume-AI/tume-ai-mcp` | MIT | 2026-10-22 | Repository for a hosted server |
| `inframaporg/mcp` | MIT | pushed 2026-11-01 | Commercial product with an open interface **[S]** |
| `aeso-mcp` on PyPI | MIT | 0.3.0, 2026-08-27 | Alberta, through official AESO APIs |
| `cyanheads/eia-energy-mcp-server`, `kerryback/eia-mcp`, `QuentinCody/eia-mcp-server`, `franklan-pm/eia-energy-data-mcp` | Mixed | 2026 | EIA only |

The GitHub projects have 0 to 3 stars, and I ran none of them. Grid Status itself still has none: zero "MCP" hits in [`llms.txt`](https://www.gridstatus.io/llms.txt) or [docs `llms.txt`](https://docs.gridstatus.io/llms.txt) **[L]**. The accurate statement: thin open wrappers exist, most dated August to October 2026, and I found no self-hosted open server that covers the major ISOs with LMPs. The strategic point at 06:571 changes. The bottom of the market is no longer empty, so an MCP server alone is not the opening. Settlement calculators remain unmatched by anything I found, but I did not search that question separately.

**40. Public hub prices (03:498, 04:338, 04:348, 05:178 to 05:179).** "No public hourly price at Mid-C or Palo Verde" and "no Southeast entry" both hold on what I read, and the 2026 file is peak-only, as note 03 says **[L]**. The hub list is overstated. EIA's page and notes 04 and 05 name ERCOT North, but it has no row in any file from 2022 to 2026. All five files hold the same seven products **[L]**.

| Product, [`ice_electric-2026.xlsx`](https://www.eia.gov/electricity/wholesale/xls/ice_electric-2026.xlsx) | Rows to trade date 2026-10-27 |
|---|---:|
| PJM WH Real Time Peak | 192 |
| Mid C Peak | 189 |
| Palo Verde Peak | 189 |
| SP15 EZ Gen DA LMP Peak | 187 |
| Nepool MH DA LMP Peak | 172 |
| NP15 EZ Gen DA LMP Peak | 90 |
| Indiana Hub RT Peak | 41 (last trade 2026-10-19) |

So EIA gives no free Texas hub, and Indiana and NP15 are thin. My reading is that missing days are days with no reported ICE trade, which makes a daily series unreliable there. Note 03's fallback of "the EIA hub file for SP15 and NP15" (03:59) is fine for SP15 and weak for NP15.

### Also corrected, outside the 40

- **`gridstatus` 0.37.0 on PyPI cannot reach MISO's keyed gateway.** Notes 01:298 and 06:111 imply the bundle works, but note 06 read `main`, not the release. The sdist's `public_certificates/miso_api/intermediate_and_root.pem` holds GlobalSign Root R3, while `apim.misoenergy.org` now chains to Root R46. `openssl s_client -CAfile` on that bundle returns code 19 **[L]**. The [CHANGELOG](https://raw.githubusercontent.com/gridstatus/gridstatus/main/CHANGELOG.md) lists the fix under `v.Next`: MISO moved the certificate on 2026-10-22, and "every request failed" **[S]**. The main-branch bundle has both roots, and GitHub's latest release is still v0.37.0 from 2026-10-23 **[L]**. Install from `main` or wait for the next release. This matters only from a US or whitelisted address.
- **NYISO `dam-clearing` (04:683).** "Not confirmed by name" can be narrowed. MST 4.2.5: "The ISO will post on the OASIS the statewide aggregate resources (Day-Ahead Energy schedules and total operating capability forecast)" **[P]**. That is a statewide KGÜP and EAK total at D-1, posted with the 11:00 schedule. The file name stays unknown.
- **SEEM's hourly price (04:360).** The feed appears live. [WRI](https://www.wri.org/technical-perspectives/southeast-energy-market-missed-cost-savings): "only after FERC approved a recent settlement has SEEM begun posting its hourly average price", and its aggregate data is "accessible only to registered users" **[S]**.

### Contradictions between files

| Files | Conflict | Resolution |
|---|---|---|
| 04:331, 05:59 | EIA-930 covers 60, 63 or 64 BAs. Note 05 calls this unresolved | [Reference Tables](https://www.eia.gov/electricity/930-content/EIA930_Reference_Tables.xlsx), updated 2026-11-01: 81 listed = 68 active + 13 retired; 68 = 60 US + 8 non-US (AESO, BCHA, HQT, IESO, MHEB, NBSO, SPC, CEN); 60 = 53 with demand + 7 generation-only. **Use 60.** The FR's 63 and the portal's 64 look like older counts, which is my inference **[P]** |
| 04:132, 06:130, 06:174 | ISO-NE web open or refused | Open, with a cookie. See claim 8 |
| 04:318, 05:207, 05:448 | EQR deadlines | Note 04's dates apply today. See claim 28 |
| 02:109, 06:559 | Note 02 cites a Glama listing of an SPP MCP connector, and note 06 finds no open MCP server | The connector is real. See claim 38 |
| 03:155, 03:755 | Note 03 describes a named report, then says "No unit availability" | The report wins. See claim 33 |
| 01:58, 04:25, 06:133, 06:134 | MISO and NYISO hosts return 403 or fail TLS | Both are true in sequence. Python's default store lacks GlobalSign Root R46, so TLS fails first. With Homebrew's CA store, MISO returns 403 from Azure and `oasis-postings` 403 from CloudFront edge `IST50-P1`. The chain is genuine, not interception **[L]** |
| 04:333, 05:23, 06:126 | EIA-930 CSV open, or 403 from Akamai | Transient. HEAD and GET both returned 200 at about 20:27 UTC **[L]**. Cause unknown, so retry 403s from EIA |
| 04:338, 05:178 | EIA hubs: eight regions or seven hubs | The page table has eight rows, the files seven products. See claim 40 |
| 01:364, 03:441, 06:28 | `gridstatus` 0.37.0 dated 2026-10-22 or 10-23 | Both. CHANGELOG says October 22, PyPI upload 2026-10-23T03:34 UTC **[L]** |
| 02:431, 05 takeaway | SMNE or EQR as the best UEVM stand-in | Different scope. SMNE is ERCOT only, and EQR excludes ERCOT by statute, [16 USC 824t(f)](https://www.law.cornell.edu/uscode/text/16/824t). See the table below |

### Closest US matches, replacing the rows in the notes

| Turkish item, timing | Best public US match | Grain | Lag | Named? | Tag |
|---|---|---|---|---|---|
| KGÜP, D-1 | None before delivery at unit level | n/a | n/a | n/a | [P], except CAISO [S] |
| KGÜP, aggregate | NYISO statewide day-ahead schedule; CAISO `ENE_SLRS` by zone | Statewide; zone | D-1 | No | [P]; [S] |
| KGÜP, later | ERCOT `60_cop_all_updates`, DAM awards in NP3-966-ER | Resource, hourly, with limits and no MW plan | D+60 | Yes | [P] |
| EAK, D-1 | ERCOT NP1-346-ER; CAISO outage reports; EIA `NUC_STATUS` | Resource or reactor | D+3; same day and D+1; same morning on weekdays | Yes | [P] and [S]; [S]; [L] |
| EAK, full fleet | ERCOT HSL in NP3-965-ER | Resource, 5-minute | D+60 | Yes | [P] |
| EAK, aggregate | PJM `day_gen_capacity`; MISO offered ECOMAX; ISO-NE `nextdayoperationalcapacityreport` | System | D-1 or near it | No | Notes; not retested |
| PMS, within the hour | Same as EAK. Nothing within the hour | Resource | Same day to D+3 | Yes | As above |
| `rt-gen` by plant, D+1 | NRC or EIA for nuclear; ERCOT Telemetered Net Output; EPA CAMPD gross load | Reactor daily; resource 5-minute; unit hourly | Same morning on weekdays; D+60; quarterly | Yes | [L]; [P] rule, [S] column; [P] |
| UEVM, M+1 | ERCOT SMNE, all fuels in ERCOT | Resource, 15-minute | D+60 | Yes | [P] |
| UEVM, elsewhere | EIA-923 net generation, all fuels at 1 MW and above; EPA CAMPD, fuel-burning only; EQR where sellers report by node | Plant monthly; unit hourly; delivery point | About M+2; quarterly; about one month after quarter end | Yes | [P]; [P]; [P] |

## Could not confirm

Treat each of these as refuted until someone reads the primary text. The secondary evidence is given so the check can be quick.

| # | Claim | What I have | Next step |
|---|---|---|---|
| 10 | CAISO OASIS needs no account or key (03:79) | `gridstatus` sends none, and apis.io says anonymous **[S]**. `caiso.com` fails DNS here **[L]** | Run one call from a US host. Spec is said to be at `caiso.com/documents/oasisapispecification.pdf` **[S]** |
| 11 | NYISO's archive is moving from `mis.nyiso.com` to `oasis-postings.prod.nysdi.com` (04:14) | gridstatus PRs [#960](https://github.com/gridstatus/gridstatus/pull/960) and [#961](https://github.com/gridstatus/gridstatus/pull/961): MIS stopped updating `isolf`, `btminstalledcapacitytracking` and `btmactualforecast` in October 2026 **[S]**. Not a full cutover: fuel mix stays on MIS, and `nyiso.py` line 1558 keeps MIS for older files **[S]**. I found no NYISO notice. `oasis.prod.nysdi.com` is a shell, last modified 2026-10-01 **[L]** | Ask NYISO, or read its Market Participant notices |
| 17 | EDAM went live 2026-05-01 with PacifiCorp, and PGE joined 2026-10-01 (03:407) | CAISO's release "EDAM is live" appears in search, and PGE's own 2026-10-01 release says it began **[S, search summaries of primary pages]**. A CAISO schedule of 2026-08-18 showed PGE "On Track" **[S]**. The EDAM GHG net export constraint did not go live at launch **[S]** | Read both releases from a US host. The facts look solid, but the tag stays [S] |
| 25 | CAISO publishes bids after 90 days (03:68, 03:151) | Client constant only **[S]**. No tariff text read | Read the CAISO tariff from a US host |

Other things I could not settle:
- **Why PJM's API returns 403 here.** Radware again, no search result, and PJM's own hosts `edart`, `oasis` and `dataminer` time out **[L]**. Note 01's "ambiguous" stands. It also means "Data Miner UI is open" is unproven from Turkey if the page calls the same API.
- **CAISO, NYISO and ERCOT data terms.** ERCOT's general terms, last updated 2023-07-20, are reported as allowing use, reproduction and redistribution of public contents "provided that the contents are not modified" and notices stay. Its API and Data Portal terms are separate, and only fragments surfaced **[S, search summary]**. For CAISO and NYISO I found nothing. Note 02:151's "ERCOT's is unknown" is therefore narrowed, not closed.
- **OASIS rate limit** of one call per 5 seconds (03:81). Client comment only **[S]**.
- **ERCOT COP fields after RTC+B,** and the SMNE unit. The public spec dates from 2024-02-21 and the live API is blocked here.
- **Which CAISO report columns exist today.** The `Resource Name` and `Curtailment MW` list comes from `caiso.py` lines 2843 to 2851 **[S]**.
- **ISO-NE Seasonal Claimed Capability as asset-level data (04:725).** The page loads, but it showed no file link in static HTML.
- **NYISO bid file names and posting cadence (04:438).** Unreachable.
- **FERC Form 714 system lambda as a Southeast price proxy (04:362).** `ferc.gov` returns 403 here. It stays unverified recollection.
- **Vendor list prices (06:479).** Search ran out before I could retry them. `www.vendr.com` pages stay 404, as note 06 says.
- **Whether HIFLD's public transmission layers survive.** Both hub hosts return an ArcGIS Hub shell **[L]**, and no layer was read.
- **The NRC file's stability.** It returned 200 once with current data, then 403 twice. Do not schedule it without a fallback to `NUC_STATUS`.

## Endpoint probes

Method: one GET per URL, reading at most 4 KB, sequential per host with a pause of 1.2 s, 25 s timeout, no credentials, and a client string that names the tool. URLs came from a parse of files 00 to 06, dropping templates with placeholders, the GitHub, PyPI and legal-text hosts checked other ways, and the Turkish and trade-press news sites. Status counts for 523 distinct URLs: 200 × 392, no HTTP response × 60, 403 × 53, 404 × 11, 401 × 4, 400 × 2, 405 × 1. A 200 on a document proves only that the host served it.

Access matrix from this network, 2026-11-01:

| System | Open from here | Needs a key or login | Refused or unreachable here | Cause known? |
|---|---|---|---|---|
| PJM | `www.pjm.com` files, Data Viewer guest pages, GATS report | API, keyed | `api.pjm.com` 403; `edart`, `oasis`, `dataminer` time out | No |
| MISO | `public-api`, `docs.misoenergy.org`, `www`, `cdn` | Data Exchange, keyed | `apim`, `data-exchange` 403 | Yes, stated: US or whitelisted IP |
| ERCOT | `developer.ercot.com` only | API: key plus token | All other `*.ercot.com` 403 | Yes, stated: non-US restricted |
| SPP | `www.spp.org`, `marketsplus.org` | None for public data | `portal`, `pubftp`, `transoutage`, `pricecontourmap` time out | No |
| CAISO | Nothing | None known | All `caiso.com` DNS failure | No |
| NYISO | `oasis.prod.nysdi.com` shell, tariff PDF | None known | `*.nyiso.com` DNS failure; `oasis-postings` 403 at edge `IST50-P1`; `api`, `icap` refused | No |
| ISO-NE | All CSV, with a cookie for `/transform/csv/` | Web Services, login | Nothing | n/a |
| EIA | `www`, `ir`, bulk files | API v2, free key | Nothing today; 403s seen earlier were transient | Partly |
| EPA | `campd.epa.gov`, `www.epa.gov` | CAM API, free key | Nothing | n/a |
| FERC | Nothing | n/a | `www`, `elibrary`, `data` 403; `eqrreportviewer` timed out | No |
| CFTC, PUDL, BPA | All tested | None | Nothing | n/a |
| Grid Status | `openapi.json`, `llms.txt`, terms PDF | API, key | `/v1/datasets` 401 by design | n/a |

Special tests [L]:

| Test | Result |
|---|---|
| TLS chain, `apim.misoenergy.org`, `data-exchange.misoenergy.org`, `oasis-postings.prod.nysdi.com`, `oasis.prod.nysdi.com` | Leaf, then `GlobalSign GCC R46 OV TLS CA 2025`, then `GlobalSign Root R46`. NYISO hosts present `CN=*.nyiso.com`. `apim` and `data-exchange` present the same certificate |
| Same four hosts with `/opt/homebrew/etc/openssl@3/cert.pem` (188 roots), verification on | MISO: 403 from Azure Application Gateway. `oasis-postings`: 403 from CloudFront, edge `IST50-P1`, on the root, `LOAD_NAME/CSV/load.csv` and `GENERATION_MAINTENANCE_REPORT/CSV/gen_maint_report.csv`. `oasis.prod.nysdi.com`: 200 shell, last modified 2026-10-01 |
| ISO-NE cold, then cookie | 403, then 7 of 7 200 `text/csv`. See claim 8 |
| EIA-930 CSV, HEAD and GET | Both 200, `application/octet-stream`, last modified 2026-11-01 15:42:23 GMT |
| `pubftp.spp.org` TCP 21, 22, 443 | All timed out. Connect only, no login |
| SPP Data Guide ZIP by HTTP range | 206, `bytes 0-0/72939814`. 77 entries, central directory at offset 72,928,668 |
| NRC 365-day file | 200 `text/plain` at first, redirecting to `/documents-reports/.../PowerReactorStatusForLast365Days.txt`. Then 403 twice, including after a 20 s wait |
| `gridstatus` MISO bundle against `apim.misoenergy.org` | Verify code 19. See the items after claim 40 |

Every URL, one row each. No HTTP means the request failed before a response; the note gives the reason. A `/secure/` redirect on `ir.eia.gov` carries a signed token, which I have left out.

**PJM** (49 URLs: 200 × 42, no HTTP × 4, 403 × 3)

| URL | Status | Content type | Note |
|---|---:|---|---|
| `https://api.pjm.com/api/v1/` | 403 | text/html |  |
| `https://api.pjm.com/api/v1/da_hrl_lmps?rowCount=1` | 403 | text/html |  |
| `https://api.pjm.com/api/v1/da_hrl_lmps?rowCount=1&startRow=1` | 403 | text/html |  |
| `https://apiportal.pjm.com/` | 200 | text/html |  |
| `https://apiportal.pjm.com/content/html_widgets/dhb6u.html` | 200 | text/html |  |
| `https://apiportal.pjm.com/developer/apis?api-version=2022-04-01-preview` | 200 | application/json |  |
| `https://dataminer.pjm.com` | no HTTP | - | timed out |
| `https://dataminer2.pjm.com/` | 200 | text/html |  |
| `https://dataminer2.pjm.com/list` | 200 | text/html |  |
| `https://dataviewer.pjm.com/dataviewer/pages/public/lmp.jsf` | 200 | text/html |  |
| `https://edart.pjm.com/reports/linesout.txt` | no HTTP | - | timed out |
| `https://edart.pjm.com/reports/voltagelimits.csv` | no HTTP | - | timed out |
| `https://gats.pjm-eis.com/gats2/PublicReports/RenewableGeneratorsRegisteredInGATS` | 200 | text/html |  |
| `https://oasis.pjm.com/` | no HTTP | - | timed out |
| `https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf` | 200 | application/pdf |  |
| `https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf` | 200 | application/pdf |  |
| `https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf` | 200 | application/pdf |  |
| `https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf` | 200 | application/pdf |  |
| `https://www.pjm.com/-/media/DotCom/documents/manuals/m29.pdf` | 200 | application/pdf |  |
| `https://www.pjm.com/-/media/DotCom/documents/manuals/m33.pdf` | 200 | application/pdf |  |
| `https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf` | 200 | application/pdf |  |
| `https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-historic-data-guide.pdf` | 200 | application/pdf |  |
| `https://www.pjm.com/-/media/DotCom/etools/edatafeed/data-license-agreement-edata-feed-data-miner-2.pdf` | 200 | application/pdf |  |
| `https://www.pjm.com/-/media/DotCom/markets-ops/ancillary/regulation-redesign-phase-2-faqs.pdf` | 200 | application/pdf |  |
| `https://www.pjm.com/-/media/DotCom/markets-ops/energy/lmp-model-info/lmp-bus-model-updates/2026/20260916-network-model-update.xlsx` | 200 | application/vnd.openxmlformats-officedocument.spreadsheetml.sheet |  |
| `https://www.pjm.com/-/media/DotCom/markets-ops/energy/lmp-model-info/lmp-bus-model-updates/lmp-bus-model.xlsx` | 200 | application/vnd.openxmlformats-officedocument.spreadsheetml.sheet |  |
| `https://www.pjm.com/-/media/DotCom/markets-ops/energy/lmp-model-info/lmp-hub-definitions.xlsx` | 200 | application/vnd.openxmlformats-officedocument.spreadsheetml.sheet |  |
| `https://www.pjm.com/-/media/DotCom/markets-ops/ftr/annual-ftr-auction/2026-2027/2026-2027-annual-auction-round-1-results.xlsx` | 200 | application/vnd.openxmlformats-officedocument.spreadsheetml.sheet |  |
| `https://www.pjm.com/-/media/DotCom/markets-ops/ftr/ftr-allocation/ftr-market-schedule/2026-ftr-arr-market-schedule.xlsx` | 200 | application/vnd.openxmlformats-officedocument.spreadsheetml.sheet |  |
| `https://www.pjm.com/-/media/DotCom/markets-ops/ftr/ftr-auction-results-example.xlsx` | 200 | application/vnd.openxmlformats-officedocument.spreadsheetml.sheet |  |
| `https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-report.pdf` | 200 | application/pdf |  |
| `https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf` | 200 | application/pdf |  |
| `https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.xlsx` | 200 | application/vnd.openxmlformats-officedocument.spreadsheetml.sheet |  |
| `https://www.pjm.com/about-pjm/legal` | 200 | text/html |  |
| `https://www.pjm.com/markets-and-operations/data-dictionary` | 200 | text/html |  |
| `https://www.pjm.com/markets-and-operations/energy/lmp-model-info.aspx` | 200 | text/html |  |
| `https://www.pjm.com/markets-and-operations/etools` | 200 | text/html |  |
| `https://www.pjm.com/markets-and-operations/etools/data-miner-2` | 200 | text/html |  |
| `https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-availability` | 200 | text/html |  |
| `https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-miner-2-release-notes.aspx` | 200 | text/html |  |
| `https://www.pjm.com/markets-and-operations/etools/dataviewer` | 200 | text/html |  |
| `https://www.pjm.com/markets-and-operations/etools/edart` | 200 | text/html |  |
| `https://www.pjm.com/markets-and-operations/etools/markets-gateway` | 200 | text/html |  |
| `https://www.pjm.com/markets-and-operations/etools/oasis` | 200 | text/html |  |
| `https://www.pjm.com/markets-and-operations/etools/upcoming-changes` | 200 | text/html |  |
| `https://www.pjm.com/markets-and-operations/ftr` | 200 | text/html |  |
| `https://www.pjm.com/markets-and-operations/ftr/historical-ftr-auction` | 200 | text/html |  |
| `https://www.pjm.com/markets-and-operations/rpm` | 200 | text/html |  |
| `https://www.pjm.com/planning/service-requests/services-request-status` | 200 | text/html |  |

**MISO** (41 URLs: 200 × 34, no HTTP × 5, 404 × 2)

| URL | Status | Content type | Note |
|---|---:|---|---|
| `https://api.misoenergy.org/MISORTWDDataBroker/DataBrokerServices.asmx?messageType=getlmpconsolidatedtable&returnType=json` | 200 | application/json |  |
| `https://apim.misoenergy.org/pricing/v1` | no HTTP | - | TLS: root not in Python store |
| `https://apim.misoenergy.org/pricing/v1/` | no HTTP | - | TLS: root not in Python store |
| `https://apim.misoenergy.org/pricing/v1/day-ahead/2026-10-31/lmp-expost` | no HTTP | - | TLS: root not in Python store |
| `https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip` | 200 | application/zip |  |
| `https://cdn.misoenergy.org/BPM-004%20FTR%20and%20ARR49548.zip` | 200 | application/zip |  |
| `https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip` | 200 | application/zip |  |
| `https://cdn.misoenergy.org/BPM-010%20Network%20and%20Commerical%20Models49557.zip` | 200 | application/zip |  |
| `https://cdn.misoenergy.org/BPM-011%20Resource%20Adequacy110405.zip` | 200 | application/zip |  |
| `https://cdn.misoenergy.org/Data%20Exchange%20Report%20to%20Endpoint%20Mapping726669.pdf` | 200 | application/pdf |  |
| `https://cdn.misoenergy.org/MISO%20Data%20Exchange%20User%20Guide674561.pdf` | 200 | application/pdf |  |
| `https://data-exchange.misoenergy.org/` | no HTTP | - | TLS: root not in Python store |
| `https://docs.misoenergy.org/marketreports/20260803_da_co.zip` | 200 | application/octet-stream |  |
| `https://docs.misoenergy.org/marketreports/20260804_da_co.zip` | 404 | application/xml |  |
| `https://docs.misoenergy.org/marketreports/20261028_rt_lmp_final.csv` | 404 | application/xml |  |
| `https://docs.misoenergy.org/marketreports/20261029_rt_lmp_prelim.csv` | 200 | application/octet-stream |  |
| `https://docs.misoenergy.org/marketreports/20261031_da_expost_lmp.csv` | 200 | application/octet-stream |  |
| `https://docs.misoenergy.org/marketreports/20261101_da_expost_lmp.csv` | 200 | application/octet-stream |  |
| `https://docs.misoenergy.org/marketreports/Cleared%20Bids_Day-Ahead%20Cleared%20Bids%20Readers%20Guide.pdf` | 200 | application/octet-stream |  |
| `https://docs.misoenergy.org/marketreports/Day-Ahead%20Cleared%20Offers_Day-Ahead%20Cleared%20Offers%20Readers%20Guide.pdf` | 200 | application/octet-stream |  |
| `https://docs.misoenergy.org/marketreports/Day-Ahead%20Market%20ExPost%20LMPs_MISO%20Pricing%20Reports%20Readers%20Guide.pdf` | 200 | application/octet-stream |  |
| `https://docs.misoenergy.org/marketreports/FTR%20Annual%20Auction%20Bids%20and%20Offers_FTR%20Auction%20Bids%20and%20Offers%20Readers%20Guide.pdf` | 200 | application/octet-stream |  |
| `https://docs.misoenergy.org/marketreports/Generation%20Fuel%20Mix%20Readers%20Guide.pdf` | 200 | application/octet-stream |  |
| `https://docs.misoenergy.org/marketreports/Multiday%20Operating%20Margin%20Forecast%20Report%20Readers%20Guide.pdf` | 200 | application/octet-stream |  |
| `https://docs.misoenergy.org/marketreports/Real-Time%20Fuel%20on%20the%20Margin_Real-Time%20Fuel%20on%20the%20Margin%20Report%20Readers%20Guide.pdf` | 200 | application/octet-stream |  |
| `https://help.misoenergy.org/knowledgebase/article/KA-01489/en-us` | 200 | text/html |  |
| `https://public-api.misoenergy.org/` | 200 | text/html |  |
| `https://public-api.misoenergy.org/api/FuelMix` | 200 | application/json |  |
| `https://public-api.misoenergy.org/api/GenerationOutages/GetGenerationOutagesPlusMinusFiveDays` | 200 | application/json |  |
| `https://public-api.misoenergy.org/api/MarketPricing/GetLmpConsolidatedTable` | 200 | application/json |  |
| `https://public-api.misoenergy.org/api/MarketPricing/GetRealTimeFiveMinExPost/Current` | 200 | application/json |  |
| `https://public-api.misoenergy.org/api/RealTimeTotalLoad` | 200 | application/json |  |
| `https://www.misoenergy.org/api/find/Optics_Models_Find_MarketReportItem/_search` | 200 | application/json |  |
| `https://www.misoenergy.org/legal/rules-manuals-and-agreements/business-practice-manuals/` | 200 | text/html |  |
| `https://www.misoenergy.org/markets-and-operations/MSE/` | 200 | text/html |  |
| `https://www.misoenergy.org/markets-and-operations/real-time--market-data/market-reports/` | 200 | text/html |  |
| `https://www.misoenergy.org/markets-and-operations/rtdataapis` | 200 | text/html |  |
| `https://www.misoenergy.org/markets-and-operations/rtdataapis/` | 200 | text/html |  |
| `https://www.misoenergy.org/meet-miso/legal-and-privacy/` | 200 | text/html |  |
| `https://www.misoenergy.org/planning/resource-adequacy2/resource-adequacy/` | 200 | text/html |  |
| `https://www.oasis.oati.com/MISO/` | no HTTP | - | timed out |

**ERCOT** (34 URLs: 403 × 19, 200 × 14, 400 × 1)

| URL | Status | Content type | Note |
|---|---:|---|---|
| `https://api.ercot.com/api/public-data` | 403 | text/html |  |
| `https://api.ercot.com/api/public-reports` | 403 | text/html |  |
| `https://api.ercot.com/api/public-reports/` | 403 | text/html |  |
| `https://apiexplorer.ercot.com/` | 403 | text/html |  |
| `https://apiexplorer.ercot.com/support` | 403 | text/html |  |
| `https://data.ercot.com/` | 403 | text/html |  |
| `https://developer.ercot.com/` | 200 | text/html |  |
| `https://developer.ercot.com/applications/ews/Document%20Revisions/` | 200 | text/html |  |
| `https://developer.ercot.com/applications/ews/Market%20Information%20Messages/Market%20LMPs%2C%20SPPs%2C%20Price%20Corrected%20LMPs%20and%20Price%20Corrected%20SPPs/` | 200 | text/html |  |
| `https://developer.ercot.com/applications/ews/Market%20Information%20Messages/RT%2015-Minute%20Price%20Adders/` | 200 | text/html |  |
| `https://developer.ercot.com/applications/ews/Market%20Information%20Messages/RT%20SCED%20Price%20Adders/` | 200 | text/html |  |
| `https://developer.ercot.com/applications/ews/Services%20Organization/` | 200 | text/html |  |
| `https://developer.ercot.com/applications/ews/ews` | 200 | text/html | redirect to `https://developer.ercot.com/applications/ews/ews/` |
| `https://developer.ercot.com/applications/pubapi/deprecation-notices/` | 200 | text/html |  |
| `https://developer.ercot.com/applications/pubapi/known-limits/` | 200 | text/html |  |
| `https://developer.ercot.com/applications/pubapi/relnotes/` | 200 | text/html |  |
| `https://developer.ercot.com/applications/pubapi/user-guide/registration-and-authentication` | 200 | text/html | redirect to `https://developer.ercot.com/applications/pubapi/user-guide/registration-and-authentication/` |
| `https://developer.ercot.com/applications/pubapi/user-guide/using-api/` | 200 | text/html |  |
| `https://developer.ercot.com/applications/pubapi/user-guide/using-ui/` | 200 | text/html |  |
| `https://developer.ercot.com/applications/rec/rec/` | 200 | text/html |  |
| `https://ercotb2c.b2clogin.com/ercotb2c.onmicrosoft.com/B2C_1_PUBAPI-ROPC-FLOW/oauth2/v2.0/token` | 400 | application/json |  |
| `https://www.ercot.com/` | 403 | text/html |  |
| `https://www.ercot.com/api/1/services/read/dashboards/fuel-mix.json` | 403 | text/html |  |
| `https://www.ercot.com/api/1/services/read/dashboards/supply-demand.json` | 403 | text/html |  |
| `https://www.ercot.com/api/1/services/read/dashboards/todays-outlook.json` | 403 | text/html |  |
| `https://www.ercot.com/content/cdr/html/current_np6788.html` | 403 | text/html |  |
| `https://www.ercot.com/content/cdr/html/real_time_system_conditions.html` | 403 | text/html |  |
| `https://www.ercot.com/files/docs/2023/06/01/09-080126_Nodal.docx` | 403 | text/html |  |
| `https://www.ercot.com/files/docs/2024/06/28/04-080126_Nodal.docx` | 403 | text/html |  |
| `https://www.ercot.com/files/docs/2024/06/28/06-082826_Nodal.docx` | 403 | text/html |  |
| `https://www.ercot.com/help/terms/data-portal` | 403 | text/html |  |
| `https://www.ercot.com/misapp/GetReports.do?reportTypeId=12301` | 403 | text/html |  |
| `https://www.ercot.com/misapp/servlets/IceDocListJsonWS?reportTypeId=12301` | 403 | text/html |  |
| `https://www.ercot.com/mp/data-products` | 403 | text/html |  |

**SPP** (29 URLs: 200 × 21, no HTTP × 8)

| URL | Status | Content type | Note |
|---|---:|---|---|
| `https://portal-mte.itespp.org` | no HTTP | - | timed out |
| `https://portal.spp.org` | no HTTP | - | timed out |
| `https://portal.spp.org/` | no HTTP | - | timed out |
| `https://portal.spp.org/file-browser-api/` | no HTTP | - | timed out |
| `https://portal.spp.org/pages/da-lmp-by-location` | no HTTP | - | timed out |
| `https://portal.spp.org/pages/rtbm-lmp-by-location` | no HTTP | - | timed out |
| `https://pricecontourmap.spp.org/pricecontourmap/` | no HTTP | - | timed out |
| `https://sppviewer.etariff.biz/dashboard` | 200 | text/html |  |
| `https://transoutage.spp.org/report.aspx?download=true` | no HTTP | - | timed out |
| `https://www.marketsplus.org/` | 200 | text/html |  |
| `https://www.spp.org/` | 200 | text/html |  |
| `https://www.spp.org/Documents/28853/SPP%20Public%20Data%20Access%2020230707.pdf` | 200 | application/pdf | redirect to `https://www.spp.org/documents/28853/spp%20public%20data%20access%2020230707.pdf` |
| `https://www.spp.org/Documents/69464/SPP%20WEIS%20Public%20Data%20Guide%20v2.pdf` | 200 | application/pdf | redirect to `https://www.spp.org/documents/69464/spp%20weis%20public%20data%20guide%20v2.pdf` |
| `https://www.spp.org/Documents/69654/Transoutage%20Specifications.pdf` | 200 | application/pdf | redirect to `https://www.spp.org/documents/69654/transoutage%20specifications.pdf` |
| `https://www.spp.org/Documents/73199/MarketsPlus%20Protocols%20-%20Combined%20-%20MPEC%20Approved%20as%20of%2020250131.pdf` | 200 | application/pdf | redirect to `https://www.spp.org/documents/73199/marketsplus%20protocols%20-%20combined%20-%20mpec%20approved%20as%20of%2020250131.pdf` |
| `https://www.spp.org/Documents/73981/Settlements_Public_Data_Guide_v2.11_20250602.pdf` | 200 | application/pdf | redirect to `https://www.spp.org/documents/73981/settlements_public_data_guide_v2.11_20250602.pdf` |
| `https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip` | 200 | application/x-zip-compressed | redirect to `https://www.spp.org/documents/75871/spp%20markets%20public%20data%20guide%20and%20samples%20v36%201.zip` |
| `https://www.spp.org/Documents/77252/Integrated%20Marketplace%20Protocols%20119%20-%20Active%20Version.zip` | 200 | application/x-zip-compressed | redirect to `https://www.spp.org/documents/77252/integrated%20marketplace%20protocols%20119%20-%20active%20version.zip` |
| `https://www.spp.org/Documents/78052/SPP%20MMU%20QSOM%20Summer%202026.pdf` | 200 | application/pdf | redirect to `https://www.spp.org/documents/78052/spp%20mmu%20qsom%20summer%202026.pdf` |
| `https://www.spp.org/Documents/78119/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.3a.zip` | 200 | application/x-zip-compressed | redirect to `https://www.spp.org/documents/78119/integrated%20marketplace%20settlements%20calculation%20guide%203.3a.zip` |
| `https://www.spp.org/markets-operations/` | 200 | text/html |  |
| `https://www.spp.org/markets-operations/spp-portal/` | 200 | text/html |  |
| `https://www.spp.org/media/2598/spp-system-interfaces-stakeholder-reference-guide.pdf` | 200 | application/pdf |  |
| `https://www.spp.org/spp-documents-filings/?id=21024` | 200 | text/html |  |
| `https://www.spp.org/spp-documents-filings/?id=21070` | 200 | text/html |  |
| `https://www.spp.org/terms-conditions/` | 200 | text/html |  |
| `https://www.spp.org/western-services/marketsplus/` | 200 | text/html |  |
| `https://www.spp.org/western-services/rto-expansion/` | 200 | text/html |  |
| `https://www.spp.org/western-services/weis/` | 200 | text/html |  |

**CAISO and West** (42 URLs: 200 × 28, no HTTP × 14)

| URL | Status | Content type | Note |
|---|---:|---|---|
| `http://oasis.caiso.com/mrioasis/logon.do` | no HTTP | - | DNS failure |
| `http://www.caiso.com/PublishedDocuments/PublicQueueReport.xlsx` | no HTTP | - | DNS failure |
| `https://feature.wecc.org/soti/index.html` | 200 | text/html |  |
| `https://oasis.caiso.com/mrioasis/logon.do` | no HTTP | - | DNS failure |
| `https://oasis.caiso.com/oasisapi/SingleZip` | no HTTP | - | DNS failure |
| `https://oasis.caiso.com/oasisapi/SingleZip?resultformat=6&queryname=PRC_LMP&version=12&startdatetime=20261030T07:00-0000&enddatetime=20261031T07:00-0000&market_run_id=DAM&node=TH_NP15_GEN-APND` | no HTTP | - | DNS failure |
| `https://oasis.caiso.com/oasisapi/SingleZip?resultformat=6&queryname=PRC_LMP&version=12&startdatetime=20261030T07:00-0000&enddatetime=20261031T07:00-0000&market_run_id=DAM&node=TH_SP15_GEN-APND` | no HTTP | - | DNS failure |
| `https://transmission.bpa.gov/Business/Operations/` | 200 | text/html |  |
| `https://transmission.bpa.gov/Business/Operations/Misc/default.aspx` | 200 | text/html |  |
| `https://transmission.bpa.gov/Business/Operations/Wind/baltwg.txt` | 200 | text/plain |  |
| `https://transmission.bpa.gov/Business/Operations/Wind/default.aspx` | 200 | text/html |  |
| `https://transmission.bpa.gov/Business/Operations/Wind/twndbspt.txt` | 200 | text/plain |  |
| `https://transmission.bpa.gov/business/operations/wind/` | 200 | text/html |  |
| `https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/2024/241223-caiso-comments-ltr-to-bpa-re-bpa-dam-evaluation-pocess.pdf` | 200 | application/pdf |  |
| `https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/20250509-dam-final-policy.pdf` | 200 | application/pdf |  |
| `https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/2026/20260312-dam-readiness-workshop-presentation.pdf` | 200 | application/pdf |  |
| `https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/2026/20260922-draft-bpa-dam-benefits-panel.pdf` | 200 | application/pdf |  |
| `https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/2026/20260922-e3-bpa-da-market-discussion.pdf` | 200 | application/pdf |  |
| `https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/2026/20260922-ppc-markets-public.pdf` | 200 | application/pdf |  |
| `https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/2026/bpa-proposed-decision-to-join-Markets-plus-letter-031626.pdf` | 200 | application/pdf |  |
| `https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf` | 200 | application/pdf |  |
| `https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20220331-eim-workshop.pdf` | 200 | application/pdf |  |
| `https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20220526-eim-workshop.pdf` | 200 | application/pdf |  |
| `https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/BPA-EIM-Pricing-Nodes.zip` | 200 | application/x-zip-compressed |  |
| `https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/overview-detailed-data-files-examples.pdf` | 200 | application/pdf |  |
| `https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/xxxxx-cust-name-gr-gen-resource-imbalance-cc64750-64600-64700-20220513-0611-td20220106-recalc70.xlsx` | 200 | application/vnd.ms-excel |  |
| `https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/xxxxx-cust-name-load-uiecc-64750-20220429-0755-td20211228-recalc70.xlsx` | 200 | application/vnd.ms-excel |  |
| `https://www.bpa.gov/energy-and-services/transmission/notices/20260121-websmartoasis-5-0-release-to-production` | 200 | text/html |  |
| `https://www.bpa.gov/energy-and-services/transmission/ttsl` | 200 | text/html |  |
| `https://www.bpa.gov/learn-and-participate/projects/day-ahead-market` | 200 | text/html |  |
| `https://www.bpa.gov/learn-and-participate/projects/energy-imbalance-market` | 200 | text/html |  |
| `https://www.caiso.com/` | no HTTP | - | DNS failure |
| `https://www.caiso.com/documents/daily-renewable-report-oct-30-2026.html` | no HTTP | - | DNS failure |
| `https://www.caiso.com/documents/fuelregion_electricregiondefinitions.xlsx` | no HTTP | - | DNS failure |
| `https://www.caiso.com/library/average-emissions-rate-reports` | no HTTP | - | DNS failure |
| `https://www.caiso.com/outlook/current/demand.csv` | no HTTP | - | DNS failure |
| `https://www.caiso.com/outlook/current/fuelsource.csv` | no HTTP | - | DNS failure |
| `https://www.caiso.com/outlook/current/supply.csv` | no HTTP | - | DNS failure |
| `https://www.caiso.com/outlook/history/20261030/fuelsource.csv` | no HTTP | - | DNS failure |
| `https://www.cbr.washington.edu/dart` | 200 | text/html |  |
| `https://www.nwrfc.noaa.gov/` | 200 | text/html |  |
| `https://www.westernpowerpool.org/` | 200 | text/html |  |

**NYISO** (14 URLs: no HTTP × 12, 200 × 2)

| URL | Status | Content type | Note |
|---|---:|---|---|
| `http://mis.nyiso.com/public/` | no HTTP | - | DNS failure |
| `http://mis.nyiso.com/public/csv/damlbmp/20261031damlbmp_zone.csv` | no HTTP | - | DNS failure |
| `https://api.prod.nysdi.com/` | no HTTP | - | connection refused |
| `https://icap.prod.nysdi.com/` | no HTTP | - | connection refused |
| `https://mis.nyiso.com/public/` | no HTTP | - | DNS failure |
| `https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf` | 200 | application/pdf |  |
| `https://oasis-postings.prod.nysdi.com/` | no HTTP | - | TLS: root not in Python store |
| `https://oasis.prod.nysdi.com/` | no HTTP | - | TLS: root not in Python store |
| `https://oasis.prod.nysdi.com/AREA_CONTROL_ERROR` | no HTTP | - | TLS: root not in Python store |
| `https://www.nyiso.com/` | no HTTP | - | DNS failure |
| `https://www.nyiso.com/documents/20142/1391047/ResponsetoBrodskyCahillCompleteDocument.pdf/a5c4d276-5208-b322-681e-469ff0dfe0eb` | no HTTP | - | DNS failure |
| `https://www.nyiso.com/documents/20142/1392225/nyiso_answr_mtn_lv_112806.pdf/10ca6b74-0459-ebb3-4946-bb3bedbcca35` | no HTTP | - | DNS failure |
| `https://www.nyiso.com/energy-market-operational-data` | no HTTP | - | DNS failure |
| `https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf` | 200 | application/pdf |  |

**ISO-NE** (29 URLs: 200 × 19, 403 × 8, 401 × 2)

| URL | Status | Content type | Note |
|---|---:|---|---|
| `https://webservices.iso-ne.com/api/v1.1` | 401 | text/html |  |
| `https://webservices.iso-ne.com/api/v1.1/hourlylmp/da/final/day/20261031.json` | 401 | text/html |  |
| `https://webservices.iso-ne.com/docs/v1.1/` | 200 | text/html |  |
| `https://www.iso-ne.com/about/key-stats/markets` | 200 | text/html |  |
| `https://www.iso-ne.com/isoexpress/` | 200 | text/html |  |
| `https://www.iso-ne.com/isoexpress/web/reports/pricing` | 200 | text/html |  |
| `https://www.iso-ne.com/legal-privacy` | 200 | text/html |  |
| `https://www.iso-ne.com/participate/support/web-services-data` | 200 | text/html |  |
| `https://www.iso-ne.com/static-assets/documents/100033/er26-925-000.pdf` | 200 | application/pdf |  |
| `https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf` | 200 | application/pdf |  |
| `https://www.iso-ne.com/static-assets/documents/2017/09/sect_i_ex_id.pdf` | 200 | application/pdf |  |
| `https://www.iso-ne.com/static-assets/documents/regulatory/tariff/attach_d/attachment_d.pdf` | 200 | application/pdf |  |
| `https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_append_f.pdf` | 200 | application/pdf |  |
| `https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_sec_13_14.pdf` | 200 | application/pdf |  |
| `https://www.iso-ne.com/static-transform/csv/histRpts/5min-rt-final/lmp_5min_20261029_16-20.csv` | 200 | text/csv | redirect to `https://www.iso-ne.com/histRpts/5min-rt-final/lmp_5min_20261029_16-20.csv` |
| `https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261001.csv` | 200 | text/csv | redirect to `https://www.iso-ne.com/histRpts/da-lmp/WW_DALMP_ISO_20261001.csv` |
| `https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261101.csv` | 200 | text/csv | redirect to `https://www.iso-ne.com/histRpts/da-lmp/WW_DALMP_ISO_20261101.csv` |
| `https://www.iso-ne.com/static-transform/csv/histRpts/nodalload/nodalloadweights_4003_202609.csv` | 200 | text/csv | redirect to `https://www.iso-ne.com/histRpts/nodalload/nodalloadweights_4003_202609.csv` |
| `https://www.iso-ne.com/static-transform/csv/histRpts/rt-lmp/lmp_rt_final_20260901.csv` | 200 | text/csv | redirect to `https://www.iso-ne.com/histRpts/rt-lmp/lmp_rt_final_20260901.csv` |
| `https://www.iso-ne.com/static-transform/csv/histRpts/rt-lmp/lmp_rt_final_20261001.csv` | 200 | text/csv | redirect to `https://www.iso-ne.com/histRpts/rt-lmp/lmp_rt_final_20261001.csv` |
| `https://www.iso-ne.com/static-transform/csv/histRpts/rt-lmp/lmp_rt_final_20261029.csv` | 200 | text/csv | redirect to `https://www.iso-ne.com/histRpts/rt-lmp/lmp_rt_final_20261029.csv` |
| `https://www.iso-ne.com/transform/csv/daasreservedata?start=20261102&end=20261102` | 403 | text/html |  |
| `https://www.iso-ne.com/transform/csv/daasstrikeprices?start=20250301&end=20250301` | 403 | text/html |  |
| `https://www.iso-ne.com/transform/csv/daasstrikeprices?start=20261102&end=20261102` | 403 | text/html |  |
| `https://www.iso-ne.com/transform/csv/fiveminlmp/current?type=prelim` | 403 | text/html |  |
| `https://www.iso-ne.com/transform/csv/hbfcmara?cp=2026&ara=ARA1` | 403 | text/html |  |
| `https://www.iso-ne.com/transform/csv/loadzonencpc?start=20261026` | 403 | text/html |  |
| `https://www.iso-ne.com/transform/csv/monthlyassetncpc?month=202606` | 403 | text/html |  |
| `https://www.iso-ne.com/transform/csv/totaltransfercapability?start=20261102` | 403 | text/html |  |

**EIA** (46 URLs: 200 × 44, 403 × 2)

| URL | Status | Content type | Note |
|---|---:|---|---|
| `https://api.eia.gov/bulk/manifest.txt` | 200 | text/plain | redirect to `https://www.eia.gov/opendata/bulk/manifest.txt` |
| `https://api.eia.gov/v2/` | 403 | application/json |  |
| `https://api.eia.gov/v2/electricity/rto/region-data/data/` | 403 | application/json |  |
| `https://atlas.eia.gov/` | 200 | text/html |  |
| `https://ir.eia.gov/ngs/methodology.html` | 200 | text/html |  |
| `https://ir.eia.gov/ngs/ngs.html` | 200 | text/html | redirect to signed `/secure/` URL |
| `https://ir.eia.gov/ngs/ngshistory.xls` | 200 | application/vnd.ms-excel | redirect to signed `/secure/` URL |
| `https://ir.eia.gov/ngs/ngsstats.xls` | 200 | application/vnd.ms-excel |  |
| `https://ir.eia.gov/ngs/notes.html` | 200 | text/html | redirect to signed `/secure/` URL |
| `https://ir.eia.gov/ngs/revisions.html` | 200 | text/html |  |
| `https://ir.eia.gov/ngs/schedule.html` | 200 | text/html |  |
| `https://ir.eia.gov/ngs/wngsr.csv` | 200 | text/plain | redirect to signed `/secure/` URL |
| `https://ir.eia.gov/ngs/wngsr.json` | 200 | application/json | redirect to signed `/secure/` URL |
| `https://www.eia.gov/about/copyrights_reuse.php` | 200 | text/html |  |
| `https://www.eia.gov/about/new/` | 200 | text/html |  |
| `https://www.eia.gov/dnav/ng/TblDefs/ng_pri_fut_tbldef2.asp` | 200 | text/html |  |
| `https://www.eia.gov/dnav/ng/hist/rngwhhdD.htm` | 200 | text/html |  |
| `https://www.eia.gov/dnav/ng/hist_xls/RNGWHHDd.xls` | 200 | application/vnd.ms-excel |  |
| `https://www.eia.gov/dnav/ng/ng_pri_fut_s1_d.htm` | 200 | text/html |  |
| `https://www.eia.gov/electricity/930-content/EIA930_Reference_Tables.xlsx` | 200 | application/vnd.openxmlformats-officedocument.spreadsheetml.sheet |  |
| `https://www.eia.gov/electricity/data/eia860/` | 200 | text/html |  |
| `https://www.eia.gov/electricity/data/eia860/xls/eia8602025.zip` | 200 | application/x-zip-compressed |  |
| `https://www.eia.gov/electricity/data/eia860m/` | 200 | text/html |  |
| `https://www.eia.gov/electricity/data/eia861/` | 200 | text/html |  |
| `https://www.eia.gov/electricity/data/eia923/` | 200 | text/html |  |
| `https://www.eia.gov/electricity/data/eia923/correction.php` | 200 | text/html |  |
| `https://www.eia.gov/electricity/data/eia923/xls/f923_2025.zip` | 200 | application/x-zip-compressed |  |
| `https://www.eia.gov/electricity/data/eia923/xls/f923_2026.zip` | 200 | application/x-zip-compressed |  |
| `https://www.eia.gov/electricity/gridmonitor/` | 200 | text/html |  |
| `https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2026_Jul_Dec.csv` | 200 | application/octet-stream |  |
| `https://www.eia.gov/electricity/monthly/pdf/technotes.pdf` | 200 | application/pdf |  |
| `https://www.eia.gov/electricity/wholesale/` | 200 | text/html |  |
| `https://www.eia.gov/electricity/wholesale/xls/ice_electric-2026.xlsx` | 200 | application/vnd.openxmlformats-officedocument.spreadsheetml.sheet |  |
| `https://www.eia.gov/electricity/wholesalemarkets/` | 200 | text/html |  |
| `https://www.eia.gov/electricity/wholesalemarkets/data.php` | 200 | text/html | redirect to `https://www.eia.gov/electricity/` |
| `https://www.eia.gov/naturalgas/weekly/` | 200 | text/html |  |
| `https://www.eia.gov/opendata/documentation.php` | 200 | text/html |  |
| `https://www.eia.gov/opendata/faqs.php` | 200 | text/html |  |
| `https://www.eia.gov/opendata/index.php` | 200 | text/html |  |
| `https://www.eia.gov/opendata/register.php` | 200 | text/html |  |
| `https://www.eia.gov/outlooks/aeo/` | 200 | text/html |  |
| `https://www.eia.gov/survey/` | 200 | text/html |  |
| `https://www.eia.gov/survey/form/eia_860/instructions.pdf` | 200 | application/pdf |  |
| `https://www.eia.gov/survey/form/eia_923/instructions.pdf` | 200 | application/pdf |  |
| `https://www.eia.gov/survey/form/eia_930/instructions.pdf` | 200 | application/pdf |  |
| `https://www.eia.gov/todayinenergy/prices.php` | 200 | text/html |  |

**EPA, DOE, CFTC, FERC, NERC, NRC** (42 URLs: 200 × 28, 403 × 9, no HTTP × 2, 404 × 2, 400 × 1)

| URL | Status | Content type | Note |
|---|---:|---|---|
| `https://api.data.gov/docs/developer-manual/` | 200 | text/html |  |
| `https://api.epa.gov/easey/camd-services/bulk-files` | 403 | application/json |  |
| `https://api.epa.gov/easey/streaming-services/swagger` | 200 | text/html |  |
| `https://campd.epa.gov/` | 200 | text/html |  |
| `https://data.ferc.gov/` | 403 | text/html |  |
| `https://doe417.pnnl.gov/` | 200 | text/html |  |
| `https://doe417.pnnl.gov/assets/index-DByRIFD9.js` | 200 | text/javascript |  |
| `https://elibrary.ferc.gov/eLibrary/search` | 403 | text/html |  |
| `https://eqrreportviewer.ferc.gov/` | no HTTP | - | timed out |
| `https://ferc.gov/news-events/news/ferc-launches-new-data-website-datafercgov` | 403 | text/html |  |
| `https://publicreporting.cftc.gov/` | 200 | text/html | redirect to `https://publicreporting.cftc.gov/stories/s/r4w3-av2u` |
| `https://publicreporting.cftc.gov/resource/72hh-3qpy.json` | 200 | application/json |  |
| `https://publicreporting.cftc.gov/resource/72hh-3qpy.json?` | 200 | application/json |  |
| `https://publicreporting.cftc.gov/resource/72hh-3qpy.json?$limit=1` | 200 | application/json |  |
| `https://publicreporting.cftc.gov/resource/72hh-3qpy.json?$limit=1&$where=cftc_contract_market_code=` | 400 | application/json |  |
| `https://www.cftc.gov/MarketReports/CommitmentsofTraders/DisaggregatedExplanatoryNotes/index.htm` | 200 | text/html |  |
| `https://www.cftc.gov/MarketReports/CommitmentsofTraders/ExplanatoryNotes/index.htm` | 200 | text/html |  |
| `https://www.cftc.gov/MarketReports/CommitmentsofTraders/HistoricalSpecialAnnouncements/index.htm` | 200 | text/html |  |
| `https://www.cftc.gov/MarketReports/CommitmentsofTraders/index.htm` | 200 | text/html |  |
| `https://www.cftc.gov/PressRoom/PressReleases/9147-25` | 200 | text/html |  |
| `https://www.cftc.gov/dea/newcot/f_disagg.txt` | 200 | text/plain |  |
| `https://www.cftc.gov/files/dea/history/fut_disagg_txt_2026.zip` | 200 | application/zip |  |
| `https://www.energy.gov/ceser/electric-disturbance-events-oe-417-annual-summaries` | 404 | text/html |  |
| `https://www.energy.gov/documents/doe-fy-2027-volume-2-eia` | 200 | application/pdf |  |
| `https://www.epa.gov/airmarkets/cam-api-portal` | 200 | text/html | redirect to `https://www.epa.gov/power-sector/cam-api-portal` |
| `https://www.epa.gov/egrid` | 200 | text/html |  |
| `https://www.epa.gov/egrid/detailed-data` | 200 | text/html |  |
| `https://www.epa.gov/egrid/download-data` | 200 | text/html | redirect to `https://www.epa.gov/egrid/detailed-data` |
| `https://www.epa.gov/egrid/egrid-questions-and-answers` | 200 | text/html | redirect to `https://www.epa.gov/egrid/frequent-questions-about-egrid` |
| `https://www.epa.gov/power-sector/cam-api-portal` | 200 | text/html |  |
| `https://www.ferc.gov/general-information-0/electric-industry-forms/form-1-1-f-3-q-electric-historical-vfp-data` | 403 | text/html |  |
| `https://www.ferc.gov/industries-data/electric/general-information/electric-industry-forms/form-no-714-annual-electric/data` | 403 | text/html |  |
| `https://www.ferc.gov/order-917` | 403 | text/html |  |
| `https://www.ferc.gov/sites/default/files/2020-11/Data_Dictionary_V3_5_Clean.pdf` | 403 | text/html |  |
| `https://www.nerc.com/` | 200 | text/html |  |
| `https://www.nerc.com/globalassets/programs/rapa/gads/feb.-5-2026-response-to-spp-mmu-appeal-under-section-1503-rop.pdf` | 200 | application/pdf |  |
| `https://www.nerc.com/globalassets/programs/rapa/gads/response-to-request-for-confidential-information_dec2025.pdf` | 200 | application/pdf |  |
| `https://www.nerc.com/pa/RAPA/gads/` | 404 | text/html |  |
| `https://www.nerc.com/programs/reliability-assessment--performance-analysis/generating-availability-data-system` | 200 | text/html |  |
| `https://www.nrc.gov/reading-rm/doc-collections/event-status/reactor-status/index.html` | 403 | text/html |  |
| `https://www.nrc.gov/reading-rm/doc-collections/event-status/reactor-status/powerreactorstatusforlast365days.txt` | 200 | text/plain | redirect to `https://www.nrc.gov/documents-reports/document-collections/events-reports-associated-with/power-reactor-status-reports/PowerReactorStatusForLast365Days.txt` |
| `https://www.oe.netl.doe.gov/` | no HTTP | - | DNS failure |

**PUDL, Grid Status and other aggregators** (92 URLs: 200 × 83, 404 × 5, 403 × 3, 401 × 1)

| URL | Status | Content type | Note |
|---|---:|---|---|
| `https://api.gridstatus.io/openapi.json` | 200 | application/json |  |
| `https://api.gridstatus.io/v1` | 200 | application/json | redirect to `https://api.gridstatus.io/v1/` |
| `https://api.gridstatus.io/v1/datasets` | 401 | application/json |  |
| `https://apis.io/apis/nyiso/nyiso-mis-public-data/` | 200 | text/html |  |
| `https://catalystcoop-pudl.readthedocs.io/en/latest/data_sources/ferc714.html` | 200 | text/html | redirect to `https://docs.catalyst.coop/pudl/en/latest/data_sources/ferc714.html` |
| `https://catalystcoop-pudl.readthedocs.io/en/latest/data_sources/ferceqr.html` | 200 | text/html | redirect to `https://docs.catalyst.coop/pudl/en/latest/data_sources/ferceqr.html` |
| `https://catalystcoop-pudl.readthedocs.io/en/latest/data_sources/index.html` | 200 | text/html | redirect to `https://docs.catalyst.coop/pudl/en/latest/data_sources/index.html` |
| `https://catalystcoop-pudl.readthedocs.io/en/nightly/data_access.html` | 200 | text/html | redirect to `https://docs.catalyst.coop/pudl/en/nightly/data_access.html` |
| `https://catalystcoop-pudl.readthedocs.io/en/nightly/data_sources/eia930.html` | 200 | text/html | redirect to `https://docs.catalyst.coop/pudl/en/nightly/data_sources/eia930.html` |
| `https://catalystcoop-pudl.readthedocs.io/en/nightly/data_sources/ferceqr.html` | 200 | text/html | redirect to `https://docs.catalyst.coop/pudl/en/nightly/data_sources/ferceqr.html` |
| `https://data.catalyst.coop/` | 200 | text/html |  |
| `https://developers.modoenergy.com/docs/authorization.md` | 200 | text/markdown |  |
| `https://developers.modoenergy.com/llms.txt` | 200 | text/plain |  |
| `https://docs.catalyst.coop/pudl/en/nightly/data_access.html` | 200 | text/html |  |
| `https://docs.catalyst.coop/pudl/en/nightly/data_sources/eia860.html` | 200 | text/html |  |
| `https://docs.catalyst.coop/pudl/en/nightly/data_sources/eia923.html` | 200 | text/html |  |
| `https://docs.catalyst.coop/pudl/en/nightly/data_sources/eia930.html` | 200 | text/html |  |
| `https://docs.catalyst.coop/pudl/en/nightly/data_sources/epacems.html` | 200 | text/html |  |
| `https://docs.catalyst.coop/pudl/en/nightly/data_sources/ferc1.html` | 200 | text/html |  |
| `https://docs.catalyst.coop/pudl/en/nightly/data_sources/ferc714.html` | 200 | text/html |  |
| `https://docs.gridstatus.io/` | 200 | text/html |  |
| `https://docs.gridstatus.io/changelog/april-2026/27-april-release-ercot-crr-datasets.md` | 200 | text/markdown |  |
| `https://docs.gridstatus.io/changelog/july-2026/8-july-add-shift-factor-exports-to-application-and-api.md` | 200 | text/markdown |  |
| `https://docs.gridstatus.io/changelog/september-2025/25-september-release-grid-status-labs.md` | 200 | text/markdown |  |
| `https://docs.gridstatus.io/data-guides/lmp-dataset-overviews.md` | 200 | text/markdown |  |
| `https://docs.gridstatus.io/data/data-exporter.md` | 200 | text/markdown |  |
| `https://docs.gridstatus.io/developers/bulk-csv-downloads/getting-started.md` | 200 | text/markdown |  |
| `https://docs.gridstatus.io/developers/concepts/handling-time.md` | 200 | text/markdown |  |
| `https://docs.gridstatus.io/developers/concepts/pagination.md` | 200 | text/markdown |  |
| `https://docs.gridstatus.io/developers/concepts/publish-time.md` | 200 | text/markdown |  |
| `https://docs.gridstatus.io/developers/guides/utility-endpoints.md` | 200 | text/markdown |  |
| `https://docs.gridstatus.io/developers/snowflake-guides/getting-started.md` | 200 | text/markdown |  |
| `https://docs.gridstatus.io/grid-status-api/rate-limits.md` | 200 | text/markdown |  |
| `https://docs.gridstatus.io/llms.txt` | 200 | text/markdown |  |
| `https://docs.singularity.energy/docs/open-grid-emissions` | 404 | text/html |  |
| `https://docs.tybaenergy.com/api/` | 200 | text/html |  |
| `https://docs.tybaenergy.com/api/forecast.html` | 200 | text/html |  |
| `https://docs.tybaenergy.com/api/historical.html` | 200 | text/html |  |
| `https://glama.ai/mcp/connectors/io.github.pipeworx-io/spp/tools/spp_files` | 200 | text/html |  |
| `https://gridstatus.io/llms.txt` | 200 | text/plain | redirect to `https://www.gridstatus.io/llms.txt` |
| `https://modoenergy.com/pricing` | 200 | text/html |  |
| `https://noreva.ai/edam-launch-day-briefing/` | 200 | text/html |  |
| `https://opensource.gridstatus.io/` | 200 | text/html | redirect to `https://opensource.gridstatus.io/en/latest/` |
| `https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/ferceqr/core_ferceqr__quarterly_index_pub/2026q1.parquet` | 200 | binary/octet-stream |  |
| `https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/ferceqr/core_ferceqr__transactions/2026q2.parquet` | 200 | binary/octet-stream |  |
| `https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/ferceqr/ferceqr_parquet_datapackage.json` | 200 | binary/octet-stream |  |
| `https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/nightly/out_eia930__hourly_operations.parquet` | 200 | binary/octet-stream |  |
| `https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/core_eia860__scd_generators.parquet` | 200 | binary/octet-stream |  |
| `https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/core_eia923__monthly_generation_fuel.parquet` | 200 | binary/octet-stream |  |
| `https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/core_eia930__hourly_operations.parquet` | 200 | binary/octet-stream |  |
| `https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/core_epa__assn_eia_epacamd.parquet` | 200 | binary/octet-stream |  |
| `https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/core_epacems__hourly_emissions.parquet` | 200 | binary/octet-stream |  |
| `https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/core_ferc714__hourly_planning_area_demand.parquet` | 200 | binary/octet-stream |  |
| `https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/core_ferc714__respondent_id.parquet` | 200 | binary/octet-stream |  |
| `https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/v2025.9.1/core_eia923__monthly_generation_fuel.parquet` | 200 | application/octet-stream |  |
| `https://singularity.energy/open-grid-emissions` | 200 | text/html |  |
| `https://software.llnl.gov/ISO-DART/user-guide/data-formats.html` | 200 | text/html |  |
| `https://www.amperon.co/products` | 200 | text/html |  |
| `https://www.argusmedia.com/en/solutions/products/argus-us-electricity` | 200 | text/html |  |
| `https://www.enverus.com/` | 200 | text/html |  |
| `https://www.enverus.com/industry/power-and-renewables/` | 200 | text/html |  |
| `https://www.enverus.com/solutions/energy-analytics/power-and-renewables/` | 403 | text/html | redirect to `https://www.enverus.com/segments/power-and-renewables/` |
| `https://www.gridstatus.io/.well-known/ai-plugin.json` | 200 | application/json |  |
| `https://www.gridstatus.io/.well-known/api-catalog` | 200 | application/linkset+json |  |
| `https://www.gridstatus.io/_mkt-assets/PricingPage-DVvwf1Gi.js` | 200 | application/javascript |  |
| `https://www.gridstatus.io/_mkt-assets/faqData-BaPGRFGG.js` | 200 | application/javascript |  |
| `https://www.gridstatus.io/legal/terms_of_use.pdf` | 200 | application/pdf |  |
| `https://www.gridstatus.io/terms` | 200 | text/html |  |
| `https://www.gridtracker.io/api/mcp` | 404 | text/html |  |
| `https://www.gridtracker.io/mcp` | 200 | text/html |  |
| `https://www.hitachienergy.com/products-and-solutions/energy-portfolio-management/market-intelligence-services/velocity-suite` | 200 | text/html | redirect to `https://www.hitachienergy.com/products-and-solutions/energy-portfolio-management/energy-analytics-software-solutions/energy-market-insights-software-solution` |
| `https://www.interconnection.fyi/` | 200 | text/html |  |
| `https://www.leveltenenergy.com/post/levelten-north-american-ppa-price-index-q3-2026` | 200 | text/html |  |
| `https://www.powersettlements.com/` | 200 | text/html | redirect to `https://powersettlements.com/` |
| `https://www.spglobal.com/energy/en/` | 403 | text/html |  |
| `https://www.spglobal.com/energy/en/commodities/electric-power` | 403 | text/html |  |
| `https://www.tybaenergy.com/` | 200 | text/html | redirect to `https://www.tyba.ai:443/` |
| `https://www.vendr.com/marketplace/enverus` | 404 | text/html |  |
| `https://www.vendr.com/marketplace/wood-mackenzie` | 404 | text/html |  |
| `https://www.vendr.com/marketplace/yes-energy` | 404 | text/html |  |
| `https://www.woodmac.com/industry/power-and-renewables/` | 200 | text/html |  |
| `https://www.woodmac.com/lens/power/` | 200 | text/html | redirect to `https://www.woodmac.com/lens/power-and-renewables/` |
| `https://www.yesenergy.com/blog/6-months-in-review-ercot-rtcb` | 200 | text/html |  |
| `https://www.yesenergy.com/products/datasignals` | 200 | text/html |  |
| `https://www.yesenergy.com/products/encompass` | 200 | text/html |  |
| `https://www.yesenergy.com/products/grid-site` | 200 | text/html |  |
| `https://www.yesenergy.com/products/infrastructure-insights` | 200 | text/html |  |
| `https://www.yesenergy.com/products/live-power` | 200 | text/html |  |
| `https://www.yesenergy.com/products/power-signals` | 200 | text/html |  |
| `https://www.yesenergy.com/products/powercore` | 200 | text/html |  |
| `https://www.yesenergy.com/products/quick-signals` | 200 | text/html |  |
| `https://www.yesenergy.com/solutions/yes-energy-ai` | 200 | text/html |  |

**Southeast and gas** (24 URLs: 200 × 14, no HTTP × 5, 403 × 5)

| URL | Status | Content type | Note |
|---|---:|---|---|
| `http://www.oasis.oati.com/SWPP/index.html` | no HTTP | - | timed out |
| `https://ebb.tceconnects.com/infopost/` | 200 | text/html |  |
| `https://infopost.enbridge.com/InfoPost/` | 200 | text/html |  |
| `https://pipeline2.kindermorgan.com/` | no HTTP | - | TLS: issuer not in Python store |
| `https://southeastenergymarket.com/faq/` | 200 | text/html |  |
| `https://southeastenergymarket.com/my-account/` | 200 | text/html |  |
| `https://southeastenergymarket.com/wp-content/uploads/2025-Annual-Report.pdf` | 200 | application/pdf |  |
| `https://southeastenergymarket.com/wp-content/uploads/FERC-Accepts-Southeast-Energy-Exchange-Market-Settlement.pdf` | 200 | application/pdf |  |
| `https://southeastenergymarket.com/wp-content/uploads/SEEM-Business-Practices-Manual.pdf` | 200 | application/pdf |  |
| `https://southeastenergymarket.com/wp-content/uploads/SEEM-Market-Rules-1.pdf` | 200 | application/pdf |  |
| `https://southeastenergymarket.com/wp-content/uploads/SEEM-TSP-NFEETS-Contacts-and-Links-2.pdf` | 200 | application/pdf |  |
| `https://www.1line.williams.com/Transco/index.html` | 403 | text/html |  |
| `https://www.cmegroup.com/` | 403 | application/json |  |
| `https://www.cmegroup.com/markets/energy/natural-gas/natural-gas.settlements.html` | 403 | application/json |  |
| `https://www.ice.com/products/Futures-Options/Energy/Electricity` | 200 | text/html |  |
| `https://www.ice.com/report-center` | 200 | text/html |  |
| `https://www.nodalexchange.com/` | 200 | text/html |  |
| `https://www.oasis.oati.com/` | no HTTP | - | timed out |
| `https://www.oasis.oati.com/woa/docs/LGEE/LGEEdocs/` | no HTTP | - | timed out |
| `https://www.oasis.tva.gov/` | no HTTP | - | DNS failure |
| `https://www.southernco.com/` | 200 | text/html | redirect to `https://www.southerncompany.com/` |
| `https://www.theice.com/marketdata/reports/` | 200 | text/html | redirect to `https://www.ice.com/report-center` |
| `https://www.tva.com/energy/transmission-system` | 403 | text/html |  |
| `https://www.tva.gov/` | 403 | text/html |  |

**Turkey** (34 URLs: 200 × 30, 405 × 1, 401 × 1, 404 × 1, no HTTP × 1)

| URL | Status | Content type | Note |
|---|---:|---|---|
| `https://giris.epias.com.tr/cas/v1/tickets` | 405 | - |  |
| `https://kayit.epias.com.tr/epias-transparency-platform-registration-form` | 200 | text/html |  |
| `https://seffaflik.epias.com.tr/electricity-service/technical/en/index.html` | 200 | text/html |  |
| `https://seffaflik.epias.com.tr/electricity-service/v1/dashboard/balancing-power-market` | 200 | application/json |  |
| `https://seffaflik.epias.com.tr/electricity-service/v1/dashboard/day-ahead-market` | 200 | application/json |  |
| `https://seffaflik.epias.com.tr/electricity-service/v1/dashboard/market-message-system` | 200 | application/json |  |
| `https://seffaflik.epias.com.tr/electricity-service/v1/dashboard/realtime-consumption` | 200 | application/json |  |
| `https://seffaflik.epias.com.tr/electricity-service/v1/dashboard/realtime-generation` | 200 | application/json |  |
| `https://seffaflik.epias.com.tr/electricity-service/v1/main/date-init` | 200 | application/json |  |
| `https://seffaflik.epias.com.tr/natural-gas-service/technical/tr/index.html` | 200 | text/html |  |
| `https://seffaflik.epias.com.tr/natural-gas-service/v1/markets/general-data/data/participant-list` | 401 | application/json |  |
| `https://seffaflik.epias.com.tr/reporting-service/technical/en/index.html` | 200 | text/html |  |
| `https://seffaflik.epias.com.tr/reporting-service/v1/data/ptf-smf-sdf` | 404 | application/json |  |
| `https://seffaflik.epias.com.tr/static/js/main.c764fee8.js` | 200 | application/javascript |  |
| `https://tideseed.github.io/eptr2/user-guide/api-calls/` | 200 | text/html |  |
| `https://webim.teias.gov.tr/file/218f9d17-2d6b-40ba-b8b5-48b165c3b000?download` | 200 | application/vnd.ms-excel |  |
| `https://webim.teias.gov.tr/file/fef61557-c33a-4928-a6e1-ed9976e15df0?download` | 200 | application/vnd.openxmlformats-officedocument.wordprocessingml.document |  |
| `https://www.epias.com.tr/about-transparency-platform` | 200 | text/html | redirect to `https://www.epias.com.tr/platform-hakkinda/` |
| `https://www.epias.com.tr/en/about-transparency-platform/` | 200 | text/html |  |
| `https://www.epias.com.tr/en/corporate/history/` | 200 | text/html |  |
| `https://www.epias.com.tr/en/day-ahead-market/processes/` | 200 | text/html |  |
| `https://www.epias.com.tr/en/intra-day-market/general-principles/` | 200 | text/html |  |
| `https://www.epias.com.tr/wp-content/uploads/2015/11/pmum-epias-gecis-hakkinda-duyuru.pdf` | 200 | application/pdf |  |
| `https://www.epias.com.tr/wp-content/uploads/2018/08/Aktif-Elektrik-Enerjisi-Tedarik-Fiyat-Endeksi-Metodolojisi-1.pdf` | 200 | application/pdf |  |
| `https://www.epias.com.tr/wp-content/uploads/2019/08/Fark-Tutar%C4%B1-Prosed%C3%BCr%C3%BC_v2_09.08.2019.docx` | 200 | application/vnd.openxmlformats-officedocument.wordprocessingml.document |  |
| `https://www.epias.com.tr/wp-content/uploads/2021/01/Dengeleme-Guc-Piyasasi-kapsaminda-Etiket-Degerlerinin-Belirlenmesi-ve-Sistem-Marjinal-Fiyatinin-Hesaplanmasi-Proseduru-11.05.2020.doc` | 200 | application/msword |  |
| `https://www.epias.com.tr/wp-content/uploads/2022/09/Gun-Oncesi-Piyasasi-Tekliflerinin-Yapisi-ve-Tekliflerin-Degerlendirilmes....docx` | 200 | application/vnd.openxmlformats-officedocument.wordprocessingml.document |  |
| `https://www.epias.com.tr/wp-content/uploads/2023/05/seffaflik-platformunda-yayimlanacak-veri-listesi.pdf` | 200 | application/pdf |  |
| `https://www.epias.com.tr/wp-content/uploads/2023/07/Gun-Oncesi-Piyasasinda-ve-Dengeleme-Guc-Piyasasinda-Asgari-ve-Azami-Fiyat-Limitlerinin-Belirlenmesine-Iliskin-Usul-ve-Esaslar.docx` | 200 | application/vnd.openxmlformats-officedocument.wordprocessingml.document |  |
| `https://www.epias.com.tr/wp-content/uploads/2024/05/EPIAS_SEFFAFLIK_BROSUR_2024.pdf` | no HTTP | - | timed out |
| `https://www.epias.com.tr/wp-content/uploads/2025/03/Gun-Oncesi-Elektrik-Piyasasi-PTF-Belirleme-Yontemi.pdf` | 200 | application/pdf |  |
| `https://www.epias.com.tr/wp-content/uploads/2025/11/cas-rest.pdf` | 200 | application/pdf |  |
| `https://www.epias.com.tr/yontem-prosedurler/` | 200 | text/html |  |
| `https://www.teias.gov.tr/duyurular/kapasite-mekanizmasi-2026-yili-haziran-ayi-odeme-listesi-hakkinda` | 200 | text/html |  |

**Gap systems and other** (47 URLs: 200 × 33, no HTTP × 9, 403 × 4, 404 × 1)

| URL | Status | Content type | Note |
|---|---:|---|---|
| `https://api.weather.gov/` | 200 | text/html |  |
| `https://apimgw.aeso.ca/public/` | 404 | application/json |  |
| `https://apps.openei.org/USURDB/` | 200 | text/html |  |
| `https://cwms-data.usace.army.mil/cwms-data/offices?format=json` | 200 | application/json |  |
| `https://data.usbr.gov/rise/api/` | 200 | application/ld+json | redirect to `https://data.usbr.gov/rise/api` |
| `https://eagle-i.doe.gov/` | 200 | text/html |  |
| `https://eerscmap.usgs.gov/uswtdb/` | no HTTP | - | DNS failure |
| `https://emp.lbl.gov/queues` | 200 | text/html |  |
| `https://energy.usgs.gov/api/uswtdb/v1/turbines?limit=1` | 200 | application/json |  |
| `https://energynow.com/2025/08/us-energy-data-agency-after-staff-cuts-delays-reports-on-uranium-international-outlook` | 403 | text/html |  |
| `https://ets.aeso.ca/` | no HTTP | - | TLS handshake failure |
| `https://hawaiianelectric.com/` | 200 | text/html | redirect to `https://www.hawaiianelectric.com/` |
| `https://hifld-geoplatform.hub.arcgis.com/` | 200 | text/html |  |
| `https://hifld-geoplatform.opendata.arcgis.com/` | 200 | text/html |  |
| `https://noaa-hrrr-bdp-pds.s3.amazonaws.com/index.html` | 200 | text/html |  |
| `https://nsrdb.nrel.gov/` | no HTTP | - | DNS failure |
| `https://odin.ornl.gov/` | 200 | text/html |  |
| `https://openenergyhub.ornl.gov/explore/dataset/ercot-unplanned-resource-outages-report/` | 200 | text/html | redirect to `https://openenergyhub.ornl.gov/explore/assets/ercot-unplanned-resource-outages-report/` |
| `https://portal.northamericanrenewableregistry.com/` | no HTTP | - | DNS failure |
| `https://reglobal.org/new-us-western-grid-edam-markets-redefining-wholesale-power-across-the-west/` | 403 | text/html |  |
| `https://reports-public.ieso.ca/public/` | 200 | text/html |  |
| `https://reports-public.ieso.ca/public/DispUnconsHOEP/` | 200 | text/html |  |
| `https://waterservices.usgs.gov/nwis/iv/?format=json&sites=14105700&parameterCd=00060&period=PT2H` | 200 | application/json |  |
| `https://www.amstat.org/docs/default-source/amstat-documents/the-nations-data-at-risk-2025/energy-information-administration.pdf` | 200 | application/pdf |  |
| `https://www.bracewell.com/resources/ferc-issues-show-cause-order-on-large-load-interconnection-reforms-to-support-data-centers-and-advanced-manufacturing/` | 200 | text/html |  |
| `https://www.ca5.uscourts.gov/Opinions/pub/10/10-60066-CV0.wpd.pdf` | 200 | application/pdf |  |
| `https://www.cenace.gob.mx/` | no HTTP | - | TLS: root not in Python store |
| `https://www.cer-rec.gc.ca/` | no HTTP | - | TLS: issuer not in Python store |
| `https://www.enelnorthamerica.com/insights/blogs/miso-2026-2027-capacity-auction-results` | 200 | text/html |  |
| `https://www.floridapsc.com/` | no HTTP | - | connection reset |
| `https://www.frcc.com/` | 200 | text/html | redirect to `https://www.frcc.com/SitePages/Homepage1.aspx` |
| `https://www.goodmorningamerica.com/amp/news/story/epa-administrator-lee-zeldin-announces-significant-agency-reorganization-121412176` | 200 | text/html |  |
| `https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025.shtml` | 200 | text/html |  |
| `https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026.shtml` | 200 | text/html |  |
| `https://www.mrets.org/` | 200 | text/html | redirect to `http://cleancounts.org/` |
| `https://www.nco.ncep.noaa.gov/pmb/products/hrrr/` | 200 | text/html |  |
| `https://www.nepoolgis.com/` | 200 | text/html | redirect to `https://nepoolgis.com/` |
| `https://www.nrel.gov/grid/solar-resource/renewable-resource-data.html` | no HTTP | - | DNS failure |
| `https://www.nwd-wc.usace.army.mil/dd/common/dataquery/www/` | no HTTP | - | TLS: issuer not in Python store |
| `https://www.potomaceconomics.com/markets-monitored/miso/` | 200 | text/html |  |
| `https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf` | 200 | application/pdf |  |
| `https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf` | 200 | application/pdf |  |
| `https://www.potomaceconomics.com/wp-content/uploads/2026/07/NYISO-Quarterly-Report_2026Q1_revised_7-20-2026.pdf` | 200 | application/pdf |  |
| `https://www.potomaceconomics.com/wp-content/uploads/2026/08/EMM-Comments-on-DAAS-Reforms_8-06-2026.pdf` | 200 | application/pdf |  |
| `https://www.propublica.org/article/the-latest-trump-and-doge-casualty-energy-data` | 200 | text/html |  |
| `https://www.troutmanenergyreport.com/?p=1207` | 403 | text/html |  |
| `https://www.wregis.org/` | 403 | text/html | redirect to `https://www.wecc.org/wregis` |

## Gaps filled

What a working analyst needs that files 00 to 06 lack. Each was absent from those files on a text search, or present only as a reachability line. Access results are [L] from this network on 2026-11-01. Descriptions marked "recollection" are mine and unverified.

| Need | System | What it gives | Access tested | Turkish equivalent |
|---|---|---|---|---|
| Unit status for nuclear, about 100 GW | [NRC Power Reactor Status](https://www.nrc.gov/documents-reports/document-collections/events-reports-associated-with/power-reactor-status-reports/PowerReactorStatusForLast365Days.txt) | Pipe-delimited `ReportDt\|Unit\|Power`, percent by reactor, last 365 days. First rows dated 10/30/2026. No note mentions the NRC | 200, then 403. Use with a fallback | Plant-level `rt-gen`, `eak` |
| Same, with history and MW | [EIA `NUC_STATUS`](https://www.eia.gov/opendata/bulk/NUC_STATUS.zip) and [outage page](https://www.eia.gov/nuclear/outages/) | Daily capacity, outage MW and percent by generator and plant from 2007-01-01. 10.9 MB ZIP of JSON lines. Weekend data "typically available on the following weekday" | 200, no key | `eak`, `mms` |
| Hydro and reservoirs | [USACE CWMS Data API](https://cwms-data.usace.army.mil/cwms-data/offices?format=json); [Reclamation RISE API](https://data.usbr.gov/rise/api/); [USGS Water Services](https://waterservices.usgs.gov/nwis/iv/?format=json&sites=14105700&parameterCd=00060&period=PT2H) | Federal water data, with exact series from recollection, plus USGS instantaneous discharge, here for Columbia River At The Dalles, Or. Notes 01, 02 and 04 say none, and 05:887 "not researched". These cover water, not confirmed plant MW | All 200 JSON, no key. `www.nwd-wc.usace.army.mil` fails TLS here | `dams-*` (DSİ) |
| Weather for load, wind and solar | [NWS API](https://api.weather.gov/); [HRRR on AWS](https://noaa-hrrr-bdp-pds.s3.amazonaws.com/index.html) | Forecast and observations; high-resolution model grids (recollection). No file treats weather as an input | Both 200 | No EPTR equivalent; Turkish analysts bring their own |
| Distribution outages | [EAGLE-I](https://eagle-i.doe.gov/); [ODIN](https://odin.ornl.gov/) | Customer outage tracking across utilities (recollection). The notes mark `planned-outages` and `unplanned-outages` as none | Both 200, contents not read | `planned-outages`, `unplanned-outages` |
| Wind fleet register | [USGS USWTDB API](https://energy.usgs.gov/api/uswtdb/v1/turbines?limit=1) | Turbine-level JSON with state, county, project name, year, project turbine count. Useful because PJM bars coordinates (01:659) | 200 JSON, no key | `ren-capacity`, in spirit `pp-list` |
| Retail tariffs | [OpenEI USURDB](https://apps.openei.org/USURDB/) | Utility rate database (recollection). EIA-861 gives averages only | 200 | EPDK tariff tables |
| Grid geography | [EIA Energy Atlas](https://atlas.eia.gov/); [HIFLD](https://hifld-geoplatform.opendata.arcgis.com/) | Map layers. HIFLD's survival is unconfirmed | Both 200 shells | No EPTR equivalent |
| Certificates | [NEPOOL GIS](https://nepoolgis.com/); WREGIS; [PJM GATS](https://gats.pjm-eis.com/gats2/PublicReports/RenewableGeneratorsRegisteredInGATS); CleanCounts; NYGATS; Texas REC | Several registries by region, none of them read here. Note 04:786 left this open | NEPOOL 200. `www.wregis.org` redirects to `wecc.org/wregis`, 403. GATS 200 | `yek-g-*` |
| Forwards | [ICE Report Center](https://www.ice.com/report-center); [Nodal Exchange](https://www.nodalexchange.com/); CME | Where power futures trade. Free settlement data is unconfirmed, and note 01:827 did not research it | ICE and Nodal home pages 200. CME 403, settlements page included | `vep-*`, VİOP |
| Canada | [IESO public reports](https://reports-public.ieso.ca/public/); AESO | Plain directory listings on IESO's side. Both are in `gridstatus`, and only note 06 covers them. Hydro-Québec appears in note 04 only as an interface or zone name, though it borders NYISO and ISO-NE | IESO 200. `ets.aeso.ca` fails TLS handshake. `apimgw.aeso.ca/public/` 404 JSON at the root | Cross-border `nominal-capacity` |
| Mexico | CENACE | Active in EIA-930 as `CEN`. No note covers it | `www.cenace.gob.mx` fails TLS in Python | Cross-border |
| Alaska, Hawaii, Puerto Rico | No market. EIA-860 and 923 only | Outside EIA-930's regions on the [reference table](https://www.eia.gov/electricity/930-content/EIA930_Reference_Tables.xlsx), and Alaska and Hawaii sit outside EQR for sole in-state sellers (05:198). A report on "the US" should say so | `www.hawaiianelectric.com` 200, no market data seen | None |

Lower priority, already in the notes: LBNL's queue compilation (`emp.lbl.gov/queues`, 200) appears only in passing, and each operator's own queue is in `gridstatus`.

### What changed in 2025 and 2026, beyond the notes

| Date | Change | Tag |
|---|---|---|
| 2025-05-28 | PUCT §25.506 amended, adding named forced outage and derate disclosure in subsection (d) | [P] |
| 2025-06-01 | EIA-930: `SIKE` activated, `HGMA` retired | [P] |
| 2025-06-24 | Last modification of EIA Wholesale Portal flat files | [L] |
| 2025-10-01 | EIA-930: `WWA` retired | [P] |
| 2025-11-07 | SEEM settlement with environmental groups, later accepted by FERC (2026-01-05, per note 04) | [S] |
| 2026-04-01 | EIA-930: `SWPW` and `BHBA` activated, `WACM` and `WAUW` retired | [P] |
| 2026-04-02 | Grid Status Terms of Use last updated | [P] |
| 2026-08 to 2026-10 | Open MCP wrappers for ISO data appear | [L] |
| 2026-10 | MIS stops updating `isolf` and two BTM files. PR #961 merged 2026-10-23 | [S] |
| 2026-10-22 | MISO's gateway moves to a GlobalSign R46 chain, breaking `gridstatus` | [S] date; [L] chain |
| 2026-11-01 | EIA-930 reference tables updated | [P] |

### What I did not cover

- I checked 40 claims, not every line. Calculations in files 01 to 04 were not rederived, apart from the arithmetic shown here.
- `00-baseline-eptr2.md` got spot checks only: version, key count, and the KGÜP, EAK and UEVM timing used in the mapping, which I took as given.
- Files 10 to 16 are out of scope.
- Sources for this file are in its links. Raw probe records stayed in my session scratchpad and are not part of this note.
