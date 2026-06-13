# Business Requirements Document (BRD)
## IT Service Management — Incident & SLA Analytics

**Author:** Mukundh Anandh
**Version:** 1.0

---

### 1. Background
The IT service desk handles thousands of incidents per year across multiple
priorities, categories, and support teams. Leadership lacks a consolidated view
of where SLA commitments are being missed and why, making it hard to target
improvement effort.

### 2. Objectives
- Provide a single view of incident volume, MTTR, and SLA performance.
- Identify the categories, teams, and conditions most associated with SLA breaches.
- Flag incidents at risk of breaching SLA so they can be prioritised proactively.
- Recommend evidence-based interventions to reduce breach rate.

### 3. Scope
**In scope:** historical incident records (open/resolve timestamps, priority,
category, assignment group, channel, site, reopen flag, SLA target).
**Out of scope:** change/problem management, asset/CMDB data, individual agent
performance.

### 4. Stakeholders
| Stakeholder | Interest |
|---|---|
| IT Service Delivery Manager | Overall SLA performance, breach reduction |
| Team Leads (L1/L2) | Team-level workload and breach drivers |
| IT Director | Trend, cost of breaches, resourcing decisions |

### 5. Success criteria
- Dashboard adopted as the monthly SLA review artifact.
- Breach drivers clearly identified and ranked.
- A working risk-flagging model with documented performance.

### 6. Assumptions & constraints
- SLA targets are fixed by priority (P1=4h, P2=8h, P3=24h, P4=72h).
- `resolution_time_hours` is post-hoc and must NOT be used as a model feature
  (target leakage).
