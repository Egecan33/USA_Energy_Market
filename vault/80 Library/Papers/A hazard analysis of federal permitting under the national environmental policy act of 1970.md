---
type: paper
title: A hazard analysis of federal permitting under the national environmental policy act of 1970
authors:
- Michael Bennon
- Daniel De La Hormaza
- R. Richard Geddes
year: 2023
venue: Journal of Regulatory Economics
doi: 10.1007/s11149-023-09465-y
url: https://doi.org/10.1007/s11149-023-09465-y
importance: core
fulltext: true
pillars:
- federal-policy-tax
- transmission-interconnection
- regulation-institutions
tags:
- pillar/federal-policy-tax
- pillar/transmission-interconnection
- pillar/regulation-institutions
signal: 4
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

Michael Bennon, Daniel De La Hormaza, R. Richard Geddes (2023). *A hazard analysis of federal permitting under the [[National Environmental Policy Act|national environmental policy act]] of 1970*. Journal of Regulatory Economics.

[doi:10.1007/s11149-023-09465-y](https://doi.org/10.1007/s11149-023-09465-y)

## Summary

The paper measures how long federal agencies take to complete environmental impact statements (EISs) under the [[National Environmental Policy Act]], from Notice of Intent to Record of Decision. It uses 1,269 EISs collected by the [[Council on Environmental Quality]], 1,161 of them with a Record of Decision dated between January 2010 and June 2018. Among completed cases the mean was about 4.5 years and the median 3.6 years.

A Cox proportional hazards model relates duration to five yes-or-no traits. Privately backed projects had almost twice the completion rate of others, an advantage that shows up while the draft and final statements are written, not in the final step to a decision. Construction projects were slower in every phase. Projects in five states with restrictive environmental laws were slower, mainly between the final statement and the decision, even after controlling for how the state voted in 2016. Projects on the federal permitting dashboard, a tool meant to speed reviews, were slower, but there were only 29 and the authors say selection of large projects may explain it. A supplemental statement had no significant effect overall.

In a subset of 556 EISs, longer documents went with longer permitting, including the phase after the document was finished, so very long "defensive" statements do not appear to shorten the last phase. Two side analyses follow. Decisions rose about 83% per week between the 2016 election and the inauguration. Under the 2009 stimulus, agencies largely picked projects whose [[Environmental Impact Statement|EIS]] was already complete, which the authors argue may favor projects with low expected returns.

The authors call the study descriptive and note that a Record of Decision does not mean construction starts.

## Question

How long do federal environmental impact statements take from Notice of Intent to Record of Decision, and which project traits are associated with faster or slower completion?

## Method

Descriptive survival analysis of 1,269 EISs with a completed final [[Environmental Impact Statement|EIS]], collected by the [[Council on Environmental Quality]]; 108 lacked a Record of Decision and are treated as right-censored. Cox proportional hazards regressions, for the whole process and by phase, use five categorical variables coded by the authors: construction, private backing, restrictive state (California, Massachusetts, Minnesota, New York, Washington), federal permitting dashboard, and supplemental EIS. Added tests cover page counts (556 EISs), state political lean (1,091 observations), and a negative binomial regression of decisions per week. Schoenfeld residuals did not reject proportional hazards. There is no causal identification.

## Findings

- For the 1,161 EISs with a Record of Decision, the mean time from Notice of Intent to decision was about 4.5 years, the median 3.6 years and the standard deviation 3.1 years, with a range of 0.29 to 24.21 years. The mean for all 1,269 permits, including unfinished ones, was 4.90 years (pp.8-10). (p. 8)
  > the mean completion time was 4.5 years, and the median was 3.6 years
- Most of the time goes into drafting. On average the draft [[Environmental Impact Statement|EIS]] took 2.6 years, the step from draft to final EIS 1.5 years, and the step from final EIS to Record of Decision 0.43 years. (p. 9)
  > the average time to complete a Draft EIS was 2.6 years
- Privately backed projects had a hazard ratio of 199% (coefficient 0.689): almost twice the chance of completing an EIS in a given period, relative to other permits. Their mean was 3.66 years, against 4.90 for all permits on the same basis. The effect is significant for the draft and final EIS phases but not from final EIS to decision, so the gain is in document preparation. (p. 14)
  > those projects have almost twice the probability of completing an EIS in a given time period relative to the other permits in our dataset
- Private projects are about 15% of the data, mostly energy projects or license renewals. The authors had expected energy permits such as power plants, transmission lines and pipelines to take longer, and their estimates did not support that. The sample does not report transmission lines separately (pp.9, 16). (p. 9)
  > Those constitute about 15% of the data set, mostly for energy-sector projects or license renewals.
- Construction projects had a hazard ratio of 72% (coefficient -0.330) and a mean of 5.21 years over all permits. Construction is the only trait significant in every phase. Department of Transportation EISs, almost all major public works, averaged 7.15 years. The authors suggest, without testing it, that more stakeholder engagement, opposition and litigation risk drive this, not necessarily greater environmental impact (pp.10-16). (p. 15)
  > Only construction was significant, with a negative coefficient, for each phase of the permitting process
- Projects in the five restrictive states had a hazard ratio of 87% (coefficient -0.140). By phase, the effect is significant only between the final EIS and the decision. It holds when the state's 2016 presidential vote is added (-0.230), so the authors point to state environmental law, not politics. The link must be indirect, because federal permits follow [[National Environmental Policy Act|NEPA]] and not state law (pp.13-17, 27). (p. 15)
  > They instead are negative and significant only between the completion of the final EIS and the ROD.
- Projects on the federal permitting dashboard, created under the FAST-41 law of 2015 to improve coordination, took longer (coefficient -0.455). Only 29 of the 1,269 permits were on it, and the authors say the result may reflect selection, if very large projects or ones affecting many stakeholders were chosen for it. (p. 18)
  > due to selection bias if projects included in the federal permitting dashboard are selected because they are very large, impact multiple stakeholders
- The authors expected projects crossing several states to take longer because of coordination, and found no such relationship. They read this as a sign that permit time may depend less on the complexity of a project or its stakeholder network than on conflict between stakeholder groups. The coefficient for this test is not reported. (p. 17)
  > we did not find a relationship between mutli-state projects and longer permit durations
- A supplemental EIS had no statistically significant effect on total duration. It went with a shorter drafting phase and a longer final phase, but only 30 permits had one. (p. 18)
  > did not have a statistically significant impact on overall permit duration, although it was significant in several phases
- Final EISs in the 556-case page-count subset averaged 673 pages in the main body and 1,693 with appendices, against a 150-page main-body limit in the council's 1978 guidance. More pages went with longer total time and a longer final phase, so "defensive" length does not appear to speed the end of the process. The authors add that length may still reduce later litigation, and that it is not clear a shorter document would cut time for a given project (pp.19-21, 26-27). (p. 21)
  > EIS’s that have very high page counts are not effective in reducing permitting times in the later phases of the process
- Once total page count is added to the model, construction and restrictive-state effects lose significance, while private backing (0.473) and the dashboard (-0.611) keep theirs. The authors say this is because the traits are correlated with longer documents; private projects finish faster regardless of page count (pp.21-22). (p. 21)
  > Several categorical variables lose significance when total page counts are included.
- EISs are the rare, heavy end of NEPA review: agencies prepare about 170 a year, against about 10,000 environmental assessments and 100,000 categorical exclusions. The paper cites 1,776 EISs in 1976 and 577 in 1984, and its own data hold 120-167 a year (pp.3, 5). (p. 5)
  > Agencies prepare approximately 170 EISs, 10,000 EAs, and apply categorical exclusions to approximately 100,000 CEs to federal actions annually.
- A 2014 [[Government Accountability Office]] study found that most agencies did not track what NEPA reviews cost them directly. One exception: the [[US Department of Energy|Department of Energy]] reported $220 million in contractor costs for 38 EISs in 2003-2012. The authors judge that such direct costs are likely small next to the indirect cost of delay and uncertainty, which they do not measure (pp.4, 18). (p. 4)
  > it spent $220 million in contractor costs on 38 EISs between 2003 and 2012
- Decisions averaged 2.94 a week. The expected number was about 83% higher per week between the 2016 election and the inauguration, and 31% lower afterward. The 55 projects decided in the transition had spent nearly 5.8 years in permitting on average. The authors decline to conclude that the Trump administration was slower overall, because the data cover less than 1.5 years of it and hold only one presidential transition (pp.22-24, 27). (p. 23)
  > show an increase in the expected number of RODs of approximately 83%
- The 2009 stimulus appears not to have sped up EISs. The final report in November 2011 listed 841 complete and 18 pending, but the authors see evidence that very few were completed under the program: projects that already had an EIS were selected. The authors argue this is a possible adverse selection problem: governments had passed over those projects before, so they were more likely to have lower expected returns (pp.25-28). (p. 26)
  > For projects requiring an EIS, “shovel ready” essentially meant “NEPA compliant.”
- A Record of Decision is not the end of a project's risk. It can select the no-build option, and lawsuits, budgets or politics can delay the action afterward. The US 70 Havelock Bypass in North Carolina spent about 24 years in permitting, was sued 13 days after its decision and could proceed only after a settlement 16 months later. Delay inside the EIS window can also come from other permits, funding or politics, so EIS duration is not a measure of NEPA alone (pp.6-8, 10, 24-25). (p. 8)
  > does not automatically mean that the action may proceed

## Mental Models

- **Conflict over complexity:** The authors' reading of the multi-state result: permit time may be driven less by how complex a project or its stakeholder network is and more by conflict between stakeholder groups. Projects spanning several states were not slower, while construction projects, which attract more opposition, were.
- **Concentrated interest speeds the paperwork:** A private sponsor bears the cost of delay directly, while delay on public projects is borne mainly by taxpayers. The authors expected this to speed permits and found faster drafting, but no significant gain in the last step from final statement to decision.
- **Defensive documentation:** The threat of a court challenge leads agencies to add pages that cover every possible topic. In these data longer documents went with longer total time and a longer final phase. High page counts may be a sign of conflict, not only a cause of delay.
- **Shovel-ready selection:** If money must be spent fast and new permits are slow, funds go to projects that already hold permits but that nobody chose to fund before. Speed of approval then selects for lower expected value.
- **Hazard ratio is not average duration:** A hazard ratio compares the chance of finishing in a given period among cases still open. With unfinished cases in the data it does not convert directly into a difference in average years: 199% for private projects goes with a mean of 3.66 years, not half the overall mean.

## Limitations

- The study is descriptive. It has no measure of a project's environmental impact, size or opposition, so the associations may reflect what kinds of projects fall in each group.
- The model explains little of the variation in duration: the reported R-squared is 0.061 for the full process.
- Data cover only EISs, less than 1% of federal permitting actions, completed in 2010-2018. The authors cannot study trends beyond that window. The paper mentions later reform laws and rule changes but does not evaluate them.
- The dashboard (29 cases) and supplemental [[Environmental Impact Statement|EIS]] (30 cases) results rest on few observations, and the authors' outlier test shows them to be more sensitive to single cases.
- The text compares private (3.66 years) and construction (5.21 years) averages, which include unfinished permits, with the 4.47-year average for completed permits only. The like-for-like average is 4.90 years (Tables 1 and 2).
- Page-count averages differ inside the paper: 661 pages plus 1,042 of appendices on p.3, against 673 plus 1,020 on pp.9 and 19. Table 2 lists 191 private projects and Table 3 lists 190.
- The authors had litigation data but did not use it in the regressions because it is self-reported, so explanations based on litigation are conjecture.

## Implications

- For schedules, the 3.6-year median and the long tail matter as well as the 4.5-year mean, and the clock used here stops at the decision, before lawsuits or construction.
- Crossing state lines was not associated with longer federal review in these data, which bears on interstate infrastructure, but the paper does not test transmission lines on their own.
- The dashboard result should not be read as an effect of the program, since the authors name selection as a likely reason.
- Page limits are not shown to save time: the authors say it is unclear that fewer pages would shorten a given review.

## Concepts

- [[Environmental Impact Statement]]
- Record of Decision
- Cox Proportional Hazards Model
- Federal Permitting Dashboard
- Defensive Environmental Review
- Categorical Exclusion
- Environmental Assessment
- [[Federal Permitting Nexus]]
- [[Project Certainty]]
