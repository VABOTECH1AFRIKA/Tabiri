param([Parameter(Mandatory=$true)][ValidateSet(
    "migrate","verify","backfill","build_gold","train","predict","test"
)][string]$Task)

switch ($Task) {
    "migrate" { python scripts/migrate.py; break }
    "verify" { python scripts/verify_leagues.py; break }
    "backfill" { python scripts/backfill.py; break }
    "build_gold" { python scripts/build_gold.py; break }
    "train" { python scripts/train.py; break }
    "predict" { python scripts/predict.py; break }
    "test" { python -m pytest; break }
}
