# 🛠️ ITSM Incident & SLA Analytics

An end-to-end IT Service Management (ITSM) analytics project: it takes raw
incident data through **SQL → Python analysis → predictive modelling →
BI dashboard → business recommendations**, framed as a real service-delivery
engagement.

Built to demonstrate the full Data Analyst / Business Analyst toolset on a
domain I know first-hand — IT service desk operations, SLA management, and
ServiceNow-style incident workflows.

**🔗 Live dashboard:** https://public.tableau.com/app/profile/mukundh.anandh/viz/analysis_17813021291800/analytics?publish=yes
![dashboard](dashboards/screenshot.png)
---

## What this demonstrates

| Layer | Tool | Artifact |
|---|---|---|
| Requirements & KPIs | BA documentation | `docs/BRD.md`, `docs/KPI_FRAMEWORK.md` |
| Data engineering | **SQL** | `sql/schema.sql`, `sql/analysis.sql` (joins, CASE, window fns) |
| EDA & analytics | **Python / pandas** | `src/analysis.py`, `figures/` |
| Predictive modelling | **scikit-learn** | SLA-breach risk classifier |
| Visualisation | **Power BI / Tableau** | `dashboards/screenshot.png` |
| Storytelling | Recommendations | `docs/RECOMMENDATIONS.md` |

## The data
`src/generate_data.py` builds a realistic synthetic incident dataset
(~4,800 incidents, 12 months) shaped like a ServiceNow export: priority,
category, assignment group, channel, site, reopen flag, SLA target, resolution
time, and breach flag. Realistic patterns are baked in (P1 rarity, business-hours
skew, seasonal spike, slow-performing teams) so the analysis surfaces genuine
insight.

## Key findings (sample run)
- SLA breaches are **concentrated in two teams** (Payroll Support L2 ~41%,
  Network Ops ~39%) vs ~26% elsewhere.
- **P1 incidents** have the highest breach rate despite lowest volume.
- **Reopened incidents** resolve far slower, inflating MTTR.

## Run it

```bash
git clone https://github.com/mukundh1825/itsm-incident-analytics
cd itsm-incident-analytics
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt

python src/generate_data.py   # builds data/raw/incidents.csv
python src/analysis.py        # KPIs, figures, SLA-breach model
# then load sql/ into SQLite/Postgres, and build the dashboard in Power BI
```

## Next steps / roadmap
- Improve the breach model (class weighting, gradient boosting, feature work).
- Build the Power BI dashboard (exec page, team drill-down, breach risk).
- Rebuild the headline view in Tableau Public for a second BI tool.
- Host the SQL DB on a free cloud tier (Supabase / RDS).

## Author
**Mukundh Anandh** — MSc Business Analytics (ML & AI), University of Surrey
[LinkedIn](https://linkedin.com/in/mukundhanandh) · [Portfolio](https://mukundh-portfolio.netlify.app) · [GitHub](https://github.com/mukundh1825)
