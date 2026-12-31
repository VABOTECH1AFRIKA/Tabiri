from sportspipe.watcher.redact import redact


def test_redaction_removes_keys_dsns_and_tokens():
    context = {
        "api_key": "secret-key",
        "dsn": "postgresql://user:password@host/db",
        "Authorization": "Bearer token",
        "safe": "visible",
    }
    result = redact(context)
    assert result["api_key"] == "[REDACTED]"
    assert result["dsn"] == "[REDACTED]"
    assert result["Authorization"] == "[REDACTED]"
    assert result["safe"] == "visible"

