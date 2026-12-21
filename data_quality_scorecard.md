# 1-Page Data Quality Scorecard & PII Governance Policy (W2D6)

## 1. DAMA-DMBOK Six Dimensions Assessment (`clean_data.csv`)

| Dimension | Definition | Test Applied | Score | Status |
| :--- | :--- | :--- | :---: | :---: |
| **Completeness** | No required values missing | `NULL rate == 0.0%` across all 8 required columns | **100%** | PASS |
| **Accuracy** | Values reflect real-world bounds | `quantity` in `[1, 100]`, `revenue > 0` | **100%** | PASS |
| **Consistency** | Uniform naming & categories | Standardized snake_case schema & valid `region` enum | **100%** | PASS |
| **Timeliness** | Data delivered within SLA | Daily batch refresh within 2-hour SLA window | **99.5%** | PASS |
| **Uniqueness** | Zero duplicate transactions | `0` duplicate `order_id` keys verified | **100%** | PASS |
| **Validity** | Conforms to regex & data types | ISO `YYYY-MM-DD` dates & RFC email regex verified | **100%** | PASS |
| **Overall Composite Score** | Weighted average across 6 DAMA dimensions | All 8 Great Expectations checks passed | **99.9%** | **PASS** |

## 2. PII Classification & Masking / Tokenisation Strategy (DPDP Act 2023)

| Column | Classification | Sensitivity | Governance & Masking Strategy |
| :--- | :--- | :--- | :--- |
| `customer_email` | **Restricted PII** | High | Hash with salted SHA-256 for joins; mask (`u***@domain.in`) in BI exports |
| `customer_id` | **Confidential PII** | Medium | Replace raw CRM ID with irreversible surrogate token (`TOK_XXXX`) |
| `region`, `category` | **Internal** | Low | Role-Based Access Control (RBAC) & Row-Level Security (RLS) by region |
| `quantity`, `revenue` | **Internal** | Low | Aggregated in BI views; audit-logged access |

## 3. Improvement Recommendations
1. **CI/CD Gatekeeper:** Run `gx_validation_report.html` automatically before loading into Power BI / Looker Studio so malformed batches quarantine before breaking executive KPIs.
2. **Automated Schema Drift Alerts:** Enforce `data-contract-sales.yaml` in GitHub Actions to block breaking column renames or type changes.
3. **DPDP Retention TTL:** Purge or anonymize raw `customer_email` records older than 24 months in staging tables.
