---
type: paper
title: Optimal Power Flow Solutions
authors:
- Hermann W. Dommel
- W.F. Tinney
year: 1968
venue: IEEE Transactions on Power Apparatus and Systems
doi: 10.1109/tpas.1968.292150
url: https://doi.org/10.1109/TPAS.1968.292150
importance: seminal
fulltext: false
pillars:
- grid-fundamentals
- wholesale-design
tags:
- pillar/grid-fundamentals
- pillar/wholesale-design
status: seed
generated: true
created: '2026-11-02'
updated: '2026-11-02'
---

Hermann W. Dommel, W.F. Tinney (1968). *Optimal Power Flow Solutions*. IEEE Transactions on Power Apparatus and Systems.

[doi:10.1109/tpas.1968.292150](https://doi.org/10.1109/tpas.1968.292150)

## Why It Matters

Turned [[Security-Constrained Economic Dispatch|economic dispatch]] on a real network into a constrained optimization built on Newton power flow, the starting point for modern OPF.

## Abstract

A practical method is given for solving the power flow problem with control variables such as real and [[Reactive Power|reactive power]] and transformer ratios automatically adjusted to minimize instantaneous costs or losses. The solution is feasible with respect to constraints on control variables and dependent variables such as load voltages, reactive sources, and tie line power angles. The method is based on power flow solution by Newton's method, a gradient adjustment algorithm for obtaining the minimum and penalty functions to account for dependent constraints. A test program solves problems of 500 nodes. Only a small extension of the power flow program is required to implement the method.
