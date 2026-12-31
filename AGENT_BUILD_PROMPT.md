# Build Tabiri: offline sports dataset and prediction system

You are the implementing engineer. Build the system described in the three specification PDFs, phase by phase, on Windows. Project root: `D:\PROJECTS\Tabiri`.

## 1. Read before writing any code

Read all three in full, in this order:

1. `D:\PROJECTS\Tabiri\01_System_Architecture_and_Strategy (1).pdf`
2. `D:\PROJECTS\Tabiri\02_Data_Analysis_and_ML_Blueprint (1).pdf`
3. `D:\PROJECTS\Tabiri\03_Project_Structure_and_Phased_Plan (1).pdf`

Check each with `Get-FileHash -Algorithm SHA256`. The hashes should start with:

- 01: `9519e345900d`
- 02: `600f9a0bd425`
- 03: `69f846aa493b`

If one differs, tell me and wait. If `spec_sources.zip` is in the root, extract it and use its `.sql` and `.txt` files as the exact source for DDL, file tree and plan. Do not retype SQL from PDF text when the file exists.

Then reply with: a short summary of the system, every contradiction or gap you found, and your plan for Phase 0. Wait for my go-ahead.

## 2. Rules

- Follow the phase order and exit criteria in document 03. Stop after each phase and report: files changed, commands run, actual test output, and what is unverified.
- Write the failing test before the logic it covers. Never skip or weaken a test to get a pass.
- Every source file stays under 300 lines.
- One API-Sports account and one key. Cache first. Never rotate keys or create accounts.
- Never invent API fields, league IDs, sample data or results. Check real responses, and record them as fixtures with secrets removed.
- `.shift(1)`, chronological walk-forward and the truncation-invariance test are mandatory.
- Do not buy or upgrade any plan. Show me the call estimate and let me decide.
- Ask before anything destructive, including dropping tables or deleting data.
- If the spec is wrong or impossible, say so, propose a change, and record approved changes in `docs/amendments.md`.
- Add `tasks.ps1` with the same targets as the Makefile, since this is Windows.

## 3. Credentials

Request these when Phase 0 first needs them. Create `.env.example`, make sure `.env` is git-ignored, and ask me to type the values into `.env` myself. Do not ask me to paste secrets into the chat, and never print or log them.

- `APISPORTS_KEY`
- `SUPABASE_ADMIN_DSN`: used only to run migrations
- `SUPABASE_PIPELINE_DSN`: a login that inherits `pipeline_writer`
- `SUPABASE_UI_DSN`: a login that inherits `ui_reader` (see section 5)

Give me the exact SQL and dashboard steps to create the logins. Prefer the Supabase session pooler if the direct connection is unreachable. Do not use the `service_role` key. Before applying migrations, show me the list and the target project, and wait for approval.

## 4. Gate 0: confirm targets

Run the league verifier, show me the candidates from `/leagues` and their seasons, and let me choose:

- which NBL (assumed Australia)
- which competition I meant by "RHL" (no league of that name appeared in the coverage list; KHL and VHL did)

Write my choices to `config/leagues.lock.json`. Backfill must refuse anything not in it. Also check which seasons my plan can access, the shape of hockey events, and whether NBL team stats include offensive rebounds and turnovers.

## 5. Desktop UI (new, added to the spec as Phase 8)

Build a desktop app with **Electron, React, TypeScript and Vite** under `desktop/`. Electron keeps the toolchain to Node and Python.

Architecture:

- React renderer → local FastAPI on `127.0.0.1` → Supabase. Electron starts and stops the Python process.
- No database DSN or API key in the renderer or in any bundled file.
- `contextIsolation` on, `nodeIntegration` off, strict content security policy, a random token per launch on every API request.

Screens:

1. Overview: backfill checkpoints, remaining quota, last run
2. Games: filter by league, season and team
3. Teams and players: win records and points, with incomplete data clearly marked
4. Predictions: home-win probability, model and as-of time
5. Model evaluation: log loss, Brier, MAE/RMSE, calibration chart
6. Watcher logs: filter by level, component and run

Version 1 is read-only; jobs run from the command line. Design for a resizable desktop window with keyboard navigation and loading, empty and error states. No live scores or streaming.

The current spec lets the serving role read only predictions. Add `migrations/005_ui_reader.sql` with a `ui_reader` role that has SELECT, with RLS policies, on the tables these screens need, and no access to `raw_payloads`. Record this as an amendment and test that writes and raw reads are denied.

Build Phase 8 after Phase 7. Before coding it, show me the screen layout and new file list.

## 6. Definition of done

- All exit criteria in documents 01-03 and section 5 are met, with test output shown.
- A fresh clone can be set up by following `README.md`.
- The end-to-end test runs from an empty database to predictions shown in the desktop app.
- You list everything still unverified or incomplete.
