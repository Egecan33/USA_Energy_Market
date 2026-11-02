"""Original 97 market-map arithmetic assertions; invoked by replay_market_map.py."""

from math import ceil

results = []


def c(label, value, printed, tolerance):
    assert abs(value - printed) <= tolerance + 1e-10, (label, value, printed)
    results.append(label)


c("conversion", 12000 / 365, 32.8767, 0.00005)
rows = [
    ("PJM 2028/29", 325, False, 118.63, 22.57, 15.05),
    ("PJM 2029/30", 337.83, False, 123.31, 23.46, 15.64),
    ("MISO 1-7", 126.19, False, 46.06, 8.76, 5.84),
    ("MISO 8/10", 116.06, False, 42.36, 8.06, 5.37),
    ("NYC", 10.98, True, 131.76, 25.07, 16.71),
    ("NY other", 4.28, True, 51.36, 9.77, 6.51),
    ("ISO-NE", 3.58, True, 42.96, 8.17, 5.45),
]
for name, p, monthly, annual, lf60, lf90 in rows:
    z = p * 12000 / 365 if monthly else p
    c(name + " annual", z * 365 / 1000, annual, 0.005)
    c(name + " LF60", 365 * z / (8760 * 0.6), lf60, 0.005)
    c(name + " LF90", 365 * z / (8760 * 0.9), lf90, 0.005)
    if monthly:
        c(name + " daily", z, {"NYC": 360.99, "NY other": 140.71, "ISO-NE": 117.70}[name], 0.005)
c("PJM cap old", 256.75 / 0.79, 325, 0.005)
c("PJM cap new", 256.75 / 0.76, 337.83, 0.005)
prices, days = [424.3, 33.92, 35.97, 7.61], [92, 91, 90, 92]
prod = [p * d for p, d in zip(prices, days, strict=False)]
for i, (value, shown) in enumerate(zip(prod, [39035.60, 3086.72, 3237.30, 700.12], strict=False)):
    c("MISO season " + str(i), value, shown, 0.005)
c("MISO days", sum(days), 365, 0)
c("MISO dollars", sum(prod), 46059.74, 0.005)
c("MISO annual", sum(prod) / 365, 126.19, 0.005)
c("MISO summer share", prod[0] / sum(prod) * 100, 84.7, 0.05)
c("MISO simple mean", sum(prices) / 4, 125.45, 0.005)
for label, p, z in [("9", 412.1, 123.12), ("8/10", 384.1, 116.06)]:
    c("MISO conditional zone " + label, (p * 92 + sum(prod[1:])) / 365, z, 0.005)
a = 325 * 365 * 0.9401
c("PJM annual", a, 111519, 0.5)
for h, e, p in [(0.6, 5256, 21.22), (0.9, 7884, 14.15)]:
    c("PJM energy " + str(h), 8760 * h, e, 0)
    c("PJM cost " + str(h), a / e, p, 0.005)
c("PJM old price same F", 28.92 * 365 * 0.9401 / 5256, 1.89, 0.005)
c("PJM requirement", 165953.5 * 0.9401, 156013, 0.5)
p = 4.13 * (1.12 - 1.058) / 0.12
c("NY ICAP", p, 2.134, 0.0005)
c("NY UCAP", p / 0.65, 3.283, 0.0005)
c("NY ceiling crossing", (1.12 - 14.16 * 0.12 / 4.13) * 100, 70.9, 0.05)
b = 22300 / 28000
s = 300 * b
c("ISO-NE ratio", b, 0.7964, 0.00005)
c("ISO-NE share", s, 238.93, 0.005)
for w, pos, neg in [(3500, 29479, 69688), (9337, 78642, 185906)]:
    c("ISO-NE earn " + str(w), (340 - s) * 5 / 60 * w, pos, 0.5)
    c("ISO-NE outage " + str(w), s * 5 / 60 * w, neg, 0.5)
c("ISO-NE rate ratio", 9337 / 3500, 2.67, 0.005)
poc = 10 * 3.2
c("ERCOT POC", poc, 32, 0)
c("ERCOT PNM", sum(max(x - poc, 0) * 0.25 for x in [5000, 2500, 60, 25]), 1866, 0)
c("ERCOT trigger hours", 315000 / (5000 - poc), 63.4, 0.05)
c("ERCOT trigger intervals", ceil(315000 / (5000 - poc) / 0.25), 254, 0)
c("ERCOT actual percent", 79 / 315 * 100, 25.1, 0.05)
c("CAISO 18%", 973 * 1.18, 1148, 0.5)
c("CAISO 17%", 973 * 1.17, 1138, 0.5)
npd = 2000 - 100 + 40 - 60
c("SPP NPD", npd, 1880, 0)
c("SPP RAR", npd * 1.16, 2180.8, 0.0001)
c("SPP deficit", npd * 1.16 - 2110, 70.8, 0.0001)
c("All-in increment", (1e9 + 1e8 + 5e7) / 1e8, 11.5, 0.005)
c("All-in total", 40 + (1e9 + 1e8 + 5e7) / 1e8, 51.5, 0.005)
c("ERCOT all-in gap", 38 - 36.94, 1.06, 0.005)
c("SPP all-in gap", 33.85 - 32.78, 1.07, 0.005)
eep = (40 + 30) / 2 + 0.5 * (1 - 0.5)
c("SEEM price", eep, 35.25, 0)
c("SEEM energy", 4 * 0.25, 1, 0)
c("SEEM seller net", eep - 1, 34.25, 0)
c("SEEM seller gain", eep - 1 - 30, 4.25, 0)
c("SEEM buyer total", eep + 0.5, 35.75, 0)
c("SEEM buyer gain", 40 - eep - 0.5, 4.25, 0)
c("SEEM benefit", 40 - 30 - 1 - 0.5, 8.5, 0)
v = 1303000
c("SEEM average MW", v / 8760, 148.7, 0.05)
c("SEEM footprint percent", v / 8760 / 180000 * 100, 0.083, 0.0005)
c("SEEM ISO-NE percent", v / (117744 * 1000) * 100, 1.11, 0.005)
c("SEEM SPP percent", v / (300382 * 1000) * 100, 0.43, 0.005)
c("SOCO balance", 21761 - 2080, 19681, 0)
c("ICE spread", 55.2 - 27.83, 27.37, 0.005)
c("ICE volume ratio", 23731 / 4351, 5.45, 0.005)
c("ICE trade ratio", 46 / 7, 6.57, 0.005)
c("ICE block inference", 25 * 16, 400, 0)
c("Quiz NYC", 10.98 * 12000 / 365, 360.99, 0.005)
c("Quiz 30-day month", 10.98 * 1000 / 30, 366, 0)
c("Quiz month error", (366 / (10.98 * 12000 / 365) - 1) * 100, 1.4, 0.05)
c("Quiz NYC annual", 10.98 * 12, 131.76, 0.005)
c("Quiz LF50", 365 * 300 / (8760 * 0.5), 25, 0)
c("Quiz LF100", 365 * 300 / 8760, 12.5, 0)
q = (50 + 38) / 2 + 0.5 * (1.2 - 0.4)
c("Quiz SEEM price", q, 44.4, 0.0001)
c("Quiz SEEM seller net", q - 1.2, 43.2, 0.0001)
c("Quiz SEEM buyer total", q + 0.4, 44.8, 0.0001)
c("Quiz SEEM seller gain", q - 1.2 - 38, 5.2, 0.0001)
c("Quiz SEEM buyer gain", 50 - q - 0.4, 5.2, 0.0001)
c("Quiz SEEM benefit", 12 - 1.6, 10.4, 0.0001)
assert len(results) == 97
print("Arithmetic PASS:", len(results), "results")
