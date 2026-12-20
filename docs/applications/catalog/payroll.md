# Payroll

Run payroll for your team, ADP-style, then pay, file and RECONCILE from the same place. Earnings codes with FLSA overtime computed per workweek; typed deductions with garnishment priority; encrypted SSN/EIN; gross-up; void corrections. Produces the NACHA ACH file your own bank executes, printable checks, Form 941/940 and Florida RT-6 worksheets, issuable W-2s and the SSA EFW2 submission, then reads your bank's returns and notifications of change back in so a failed deposit is visible instead of silent. Deterministic: no LLM computes a dollar, and every tax constant cites the primary IRS/SSA document it was verified against. Open Swarm computes and produces; your bank and the agencies execute. It transmits nothing.

Package `payroll`, version **2.4.3**, suite `ai-finance`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/payroll/oshal-app.yaml).

## First workflow

1. Enter a small test team's earnings and deductions and calculate a payroll run.
2. Review overtime, gross-to-net totals and reconciliation before a separately approved pay or filing operation.

Open **Payroll** (`/api/payroll/`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/payroll/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

Declared server capabilities: `test-catalog`, `memory`, `app-dependencies`. A newer capability declaration does not add that capability to an older server image.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

The package declares 3 migration files; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/payroll/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `payroll_company`, `payroll_employees`, `payroll_bank_accounts`, `payroll_deduction_elections`, `payroll_runs`, `payroll_run_lines`, `payroll_line_earnings`, `payroll_line_deductions` (see migrations for the rest).

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **2.3.7** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned snapshot (through `2.4.36`):** primary-source verified 2026 withholding rules and quarterly SUTA/withholding return worksheets across all 50 US states plus DC (`51/51` verified jurisdictions alongside Florida RT-6), **370 verified 2026 local, county, city, transit, OPT/LST, SDI and PFML tax jurisdictions across 8 complete states** (`CO`, `DE`, `IN`, `MD`, `MI`, `MO`, `NY`, `OR` plus expanded Ohio RITA/CCA/municipal, Pennsylvania Act 32/Act 7, Kentucky and Alabama occupational jurisdictions, `2.4.24`–`2.4.35`), an isolated read-only Employee Self-Service portal (`/my/profile`, `/my/stubs`, `/my/w2`) with `ENABLE` and `FORCE ROW LEVEL SECURITY` (`2.4.22`), step-by-step statutory garnishment priority waterfall preview and itemized stub rows (`2.4.23`), and Annual Employer Tax Reconciliation (Form 941 Q1–Q4 vs. Form W-3 CAWR tie-out, Form 940 FUTA + Schedule A credit reduction, 51-jurisdiction state annual roll-up and native formula-safe CSV export at `/forms/annual-reconciliation/csv`, `2.4.27`); plus expansion to **415 verified 2026 local, county, city, transit, OPT/LST, SDI and PFML tax jurisdictions** with deterministic local tax rate/cap verification (`2.4.36`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/payroll/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/payroll/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/payroll.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/payroll/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/payroll/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)
