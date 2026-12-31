from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]


def test_phase0_migrations_exist():
    missing = [
        name
        for name in (
            "001_core.sql",
            "002_players.sql",
            "003_observability.sql",
            "004_security.sql",
        )
        if not (ROOT / "migrations" / name).is_file()
    ]
    assert not missing, f"Phase 0 migrations are absent: {', '.join(missing)}"


def test_phase0_league_lock_exists():
    assert (ROOT / "config" / "leagues.lock.json").is_file()
