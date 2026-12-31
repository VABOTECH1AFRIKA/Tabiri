# Tabiri / sports-pipeline

Tabiri is an offline historical sports dataset and calibrated prediction system.

## Phase 0 setup

1. Create a virtual environment:
   `py -3.11 -m venv .venv`
2. Activate it:
   `.\\.venv\\Scripts\\Activate.ps1`
3. Install locked dependencies:
   `python -m pip install --require-hashes -r requirements.lock`
4. Copy `.env.example` to `.env`.
5. Enter secrets directly into `.env`. Do not paste them into chat.
6. Run tests:
   `python -m pytest`

The current repository is in Phase 0. Migration and API calls remain gated by
credential, target, and migration approval.

## Provider and account rule

Tabiri may legitimately use two distinct data providers or sources, such as
API-Sports plus a secondary licensed hockey or archive adapter. These are
separate providers, not one monolithic feed.

"One account, one key" prohibits multi-account creation, fake email rotation,
and key-pooling within a single provider. It does not forbid separate
legitimate credentials or adapters for distinct providers.

Keep a separate configuration/environment key, rate-limit budget, audit log,
and source tag for each provider. Never pool, rotate, or substitute one
provider's key for another provider's key.


