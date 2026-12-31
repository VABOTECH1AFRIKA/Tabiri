from pydantic import SecretStr

from sportspipe.core.settings import Settings


def test_missing_api_key_fails_fast(monkeypatch):
    monkeypatch.delenv("APISPORTS_KEY", raising=False)
    try:
        Settings(_env_file=None)
    except Exception as exc:
        assert "APISPORTS_KEY" in str(exc)
    else:
        raise AssertionError("Settings accepted a missing API key")


def test_repr_never_exposes_secret(monkeypatch):
    monkeypatch.setenv("APISPORTS_KEY", "super-secret")
    settings = Settings(_env_file=None)
    assert isinstance(settings.apisports_key, SecretStr)
    assert "super-secret" not in repr(settings)

