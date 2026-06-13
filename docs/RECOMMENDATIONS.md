# Findings & Recommendations — ITSM Incident Analytics

> Fill the bracketed numbers from your own run of `src/analysis.py`. Sample
> findings below are from the bundled synthetic dataset — replace with yours.

## Key findings
1. **Two teams drive most breaches.** Payroll Support L2 (~41%) and Network Ops
   (~39%) breach SLA far above the ~26% of other teams.
2. **Reopened incidents resolve much slower**, inflating MTTR and breaches.
3. **P1 incidents, though rare (~4% of volume), have the highest breach rate** —
   the highest-risk failures are also the least reliably met.
4. **Seasonal spike** in volume around year-end correlates with higher breach rate.

## Recommendations
| # | Recommendation | Evidence | Expected impact |
|---|---|---|---|
| 1 | Targeted SLA review + resourcing for Payroll Support L2 and Network Ops | These two teams carry the highest breach rates | Largest single reduction in overall breach rate |
| 2 | Root-cause the reopen drivers; add a resolution-quality check before close | Reopened tickets resolve far slower | Lower reopen + MTTR |
| 3 | Ring-fence P1 capacity / dedicated swarm for P1 | P1 breach rate highest despite low volume | Protects highest-risk incidents |
| 4 | Pre-stage extra cover ahead of the seasonal spike | Volume + breach both rise year-end | Smooths peak-period performance |

## "So what" (the consultant line)
Breaches are concentrated, not random — a small number of teams, the reopen loop,
and the P1 tier account for most of the SLA risk. Effort focused there yields the
biggest return, rather than spreading improvement thinly across all teams.
