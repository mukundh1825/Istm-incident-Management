# KPI Framework — ITSM Incident Analytics

Translating the business questions into measurable, defined metrics.

| KPI | Definition | Why it matters | Target |
|---|---|---|---|
| **Incident Volume** | Count of incidents in period | Demand / workload signal | Trend ↓ or stable |
| **MTTR** (Mean Time To Resolve) | AVG(resolved_at − opened_at) in hours | Core efficiency measure | ↓ vs prior period |
| **SLA Breach Rate** | % of incidents where resolution_time > SLA target | Primary service-quality KPI | < 20% |
| **First-Time-Fix Rate** | % of incidents not reopened | Quality of resolution | > 90% |
| **Reopen Rate** | % of incidents reopened | Rework / quality issue | < 8% |
| **Breach Rate by Priority** | SLA breach rate split by P1–P4 | P1 breaches carry most risk | P1 < 10% |
| **Breach Rate by Team** | SLA breach rate per assignment group | Pinpoints where to intervene | No team > 30% |
| **At-Risk Incidents** | Count flagged high breach-probability by model | Enables proactive triage | Operational |

### Metric definitions (precise)
- **Resolution time:** `(resolved_at - opened_at)` expressed in hours.
- **SLA target:** by priority — P1=4h, P2=8h, P3=24h, P4=72h.
- **Breached:** `resolution_time_hours > sla_target_hours`.
- **Period:** calendar month unless stated otherwise.
