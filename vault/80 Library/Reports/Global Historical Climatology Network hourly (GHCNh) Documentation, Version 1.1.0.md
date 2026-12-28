---
type: report
title: Global Historical Climatology Network hourly (GHCNh) Documentation, Version 1.1.0
publisher: NOAA National Centers for Environmental Information
year: 2026
url: https://www.ncei.noaa.gov/products/global-historical-climatology-network-hourly
importance: core
fulltext: true
pillars:
- data-analytics
tags:
- pillar/data-analytics
signal: 3
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

[[National Oceanic and Atmospheric Administration|NOAA]] National Centers for Environmental Information (2026). *Global Historical Climatology Network hourly (GHCNh) Documentation, Version 1.1.0*.

[Source](https://www.ncei.noaa.gov/products/global-historical-climatology-network-hourly)

## Summary

This is the user documentation for version 1.1.0 of the Global Historical Climatology Network hourly (GHCNh), updated March 10, 2026 by [[National Oceanic and Atmospheric Administration|NOAA]]'s National Centers for Environmental Information. GHCNh replaces the older Global Hourly product, also known as the Integrated Surface Dataset (ISD), and version 1.1.0 supersedes all earlier GHCNh versions.

Data can be downloaded as one file per station for the whole period of record, one file per station and year, or one archive per year with all stations. Files are pipe-separated text, and Parquet is also offered for the station-by-year files. Each row is one observation at one station and time, in UTC, with 53 variables. Every variable has five companion fields: measurement code, quality code, report type, source code and the station identifier used by the source.

Most of the document explains how to read those codes. One common set of quality checks covers only six variables: temperature, dew point, two pressure measures, wind direction and wind speed. All other variables keep the quality codes of their original source, so the same digit can mean different things. Relative humidity and wet-bulb temperature are derived values for most listed sources.

Precipitation gets its own section. Airport stations send routine reports near the end of the hour and extra reports when conditions change, and the precipitation in these reports is a running total for that hour. The hourly total is therefore the last report of the hour. A worked example shows rainfall growing from 0.65 to 1.86 inches across three reports. Several details, including the column list, source list, sky cover and present weather codes, are left to companion files. The document gives no station counts and no accuracy measures.

## Question

How are GHCNh version 1.1.0 files organized, and how should users read their variables, units, time stamps, quality flags and source codes?

## Method

Technical documentation of a public dataset, with file layouts, code tables and one worked precipitation example. It is not a study and contains no analysis of the data. All 18 pages were read. The companion files it points to (columns, version updates, source list, sky cover, present weather) were not part of the supplied text.

## Findings

- GHCNh replaces [[National Oceanic and Atmospheric Administration|NOAA]]'s legacy Global Hourly product, also known as the Integrated Surface Dataset (ISD). Version 1.1.0, updated March 10, 2026, supersedes all earlier GHCNh versions. A companion file, ghcnh-columns.pdf, matches GHCNh columns to ISD code groups and lists the changes from version 1.0.1. (p. 1)
  > The GHCNh data set replaces the legacy “Global Hourly” product
- Bulk data comes in three forms: one file per station for its period of record, one file per station and year, and one tar archive per year with all stations. Text files are pipe-separated (.psv). The by-year directory also has Parquet files; the by-station directory is described with psv files. A separate inventory file, ghcnh-inventory.txt, counts records by month for each station. (p. 3)
  > there are psv and Parquet directories for station-by-year data files
- Each file has 329 columns. There are 53 variables, each followed by five attribute fields (measurement code, quality code, report type, source code, source station ID), which makes 318 columns; the other 11 hold station identity, coordinates, elevation and time (the split is this extraction's arithmetic from pages 5-6 and 18). (p. 18)
  > Files have 329 columns and include individual columns for Year, Month, Day, Hour, and Minute
- Station identifiers have 11 characters: a two-letter FIPS 10-4 country code, one network code letter and an eight-character station number. For US stations with network code W, which covers most airport sites, the last five digits are the WBAN number, so Chicago O'Hare (WBAN 94846) is USW00094846. (p. 4)
  > the last 5 digits of the GHCN station identifier is the WBAN ID
- Every observation is stamped in Coordinated Universal Time (UTC), as an [[Independent System Operator|ISO]] 8601 date-time and as separate year, month, day, hour and minute fields. (p. 6)
  > plus the Year, Month, Day, Hour and Minute in Coordinated Universal Time (UTC)
- Values are metric: temperature, dew point and wet bulb in °C to tenths, pressure in hPa, wind speed and gust in meters per second, precipitation and snow depth in millimeters, visibility in kilometers, relative humidity in whole percent. (p. 7)
  > wind_speed = Wind Speed (meters per second)
- A wind direction of 000 means calm. True north is reported as 360, so zero is not a direction and should not be averaged as one (the averaging point is this extraction's inference). (p. 7)
  > A direction of “000” is given for calm winds
- Rows are not evenly spaced in time. Routine airport reports (FM-15) usually come at or after minute 45 of the hour, special reports (FM-16) come when conditions change, and some airports report more than once an hour, for example every 20 minutes, even when nothing changes. (p. 16)
  > Some airport sites routinely report more frequently than once per hour
- When a station sends several reports within an hour, precipitation is a running total for that hour. The hourly total is the value in the last report, usually the routine one near the end of the hour; the minute differs from station to station. Separate columns hold 3- to 24-hour totals from SYNOP reports and 5- and 15-minute totals (pp. 8-9). (p. 17)
  > the precipitation totals represent a running total for that hour
- Worked example: after a routine report at 12:55 UTC, a station reports 0.65 inches at 13:15, 1.70 at 13:35 and 1.86 at 13:55. The hourly total is 1.86 inches (47.2 mm), and the differences of 1.05 and 0.16 inches are the rain between reports. Adding the three values would give 4.21 inches, more than twice the true total (this extraction's arithmetic). (p. 17)
  > P0186 in the 13:55 report means 1.86 inches of rain (47.2 mm) since the last routine METAR
- Common quality checks are applied after the sources are merged, but only to temperature, dew point, station pressure, sea level pressure, wind direction and wind speed. Their letter codes name the failed check, for example s for spike, k for repeating streaks and n for disagreement with neighbors. (p. 12)
  > A general set of quality control checks is applied to a subset of variables
- Other variables keep the quality codes of their original source, and the same digit can mean opposite things. In sources such as 335 and 343, code 5 means all checks passed; in sources such as 220 to 223, code 5 means removed. Codes 2 and 3 mean suspect and erroneous in both groups. A filter therefore has to read the source code together with the quality code. (p. 13)
  > 5 = Passed all quality control checks, data originate from an NCEI data source
- For 14 listed sources, relative humidity and wet-bulb temperature are calculated from other measurements. Such values carry measurement code D, and quality flag f warns that one of the inputs was suspect or in error. (p. 14)
  > relative humidity and wet-bulb temperature are not directly measured, but rather derived from other measured variables
- Hourly precipitation from source 382 has special cases: measurement code Z marks a zero that was assumed because nothing was reported (as a quality code, Z means something else), quality code A marks an accumulation over more than one hour, and missing hours are most reliably found by testing for the value -9999. (p. 14)
  > test if the precipitation value is equal to the special missing value of -9999
- One station's record can combine several sources and report types. For the US, METAR observations appear in sources 343, 335, 220, 221 and 223, and airways reports were used before METAR was adopted, with 1996 given as the date. The report type field shows where a precipitation value came from. (p. 17)
  > There are multiple sources that contain METAR observations.
- The REM column (called remarks in earlier versions) holds the raw report in its original coded format, for example METAR or SYNOP, so a decoded value can be checked against the message it came from. (p. 9)
  > Hourly Remarks present the raw surface observation data in the original format

## Mental Models

- **A value is only readable with its attributes:** Each number comes with fields for how it was measured, how it was checked, what report carried it and which source supplied it. Because code lists differ by source, the value, the quality code and the source code form one unit and should stay together through a pipeline (pp. 6 and 9-15; the last step is this extraction's inference).
- **Hourly means reports within the hour, not one row per hour:** The product is called hourly, but it stores observations at the minute they were sent. An hourly series has to be built by a rule. For precipitation the document gives one: take the last report of the hour. For temperature and other variables it gives none (pp. 16-17).
- **Running totals are differenced, not summed:** If each report restates the total since the last routine report, the last value is the hour's total and the difference between two reports is the amount that fell between them. Summing counts the same rain more than once (p. 17; the warning on summing is this extraction's inference).

## Limitations

- This is a format guide. It gives no station count, coverage map, update frequency, error rates or comparison of GHCNh values with ISD values.
- Key details sit in companion files that were not supplied: the full column list with the ISD crosswalk, the changes from version 1.0.1, the source code list, sky cover codes and present weather codes. Source numbers are therefore quoted here without names.
- The document says GHCNh replaces ISD but gives no date on which ISD updates stop.
- The general quality checks are listed by name only, and the method is referred to a Copernicus land data user guide that is not reproduced.
- Trace precipitation is described in two ways: Table 1 says a T in the measurement code column (p. 7), while Table 2 lists code 2 as trace for most sources (p. 10). Files should be inspected before a rule is written.
- The sentence on report types before METAR adoption (p. 17) is unclear about which date applies to North America and which to the rest of the world.
- The document does not discuss energy use. The remarks on load and weather pipelines in this extraction follow from the registry entry and from general reading of the format, not from [[National Oceanic and Atmospheric Administration|NOAA]].

## Implications

- Convert UTC to the local market time zone, including daylight saving time, before joining the data to load or price series.
- Convert units on import, since US load models often use °F, mph and inches, and test the conversion on one known station.
- Pick a rule for the hourly temperature, such as the routine FM-15 report closest to the hour, write it down and apply it to the whole history.
- Build quality filters as a table keyed by source and code. A single list of good codes for all sources will keep bad values or drop good ones.
- Map stations from ISD to GHCNh through the WBAN digits for US airports, and through ghcnh-station-list for the rest.
- Record the GHCNh version with each download, because version 1.1.0 changed columns from 1.0.1.
- Before using a long history for [[Weather Normalization|weather normalization]], plot it by source code to see whether a change of source or report type coincides with a jump.

## Concepts

- Global Historical Climatology Network Hourly
- Integrated Surface Dataset
- Surface Weather Observation
- [[Anomalous Data Screening]]
- [[Extract Transform Load Pipeline]]
- [[Series Break]]
- [[Data Vintage]]
- [[Weather Normalization]]
