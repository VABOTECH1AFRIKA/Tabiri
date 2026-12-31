import os
from pathlib import Path
from typing import Any

from pydantic import BaseModel, SecretStr

from .errors import ConfigurationError

_UNSET = object()


def _parse_env_file(path: Path) -> dict[str, str]:
    values: dict[str, str] = {}
    if not path.exists():
        return values
    for line in path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or "=" not in stripped:
            continue
        key, value = stripped.split("=", 1)
        values[key.strip()] = value.strip().strip("\"'")
    return values


class Settings(BaseModel):
    apisports_key: SecretStr
    supabase_admin_dsn: SecretStr | None = None
    supabase_pipeline_dsn: SecretStr | None = None
    supabase_ui_dsn: SecretStr | None = None

    def __init__(self, _env_file: Any = _UNSET, **values: Any) -> None:
        source = dict(values)
        env_values = os.environ.copy()
        if _env_file is _UNSET:
            env_values.update(_parse_env_file(Path(".env")))
        elif _env_file is not None:
            env_values.update(_parse_env_file(Path(_env_file)))
        source.setdefault("apisports_key", env_values.get("APISPORTS_KEY"))
        source.setdefault("supabase_admin_dsn", env_values.get("SUPABASE_ADMIN_DSN"))
        source.setdefault("supabase_pipeline_dsn", env_values.get("SUPABASE_PIPELINE_DSN"))
        source.setdefault("supabase_ui_dsn", env_values.get("SUPABASE_UI_DSN"))
        if not source.get("apisports_key"):
            raise ConfigurationError("APISPORTS_KEY is required")
        super().__init__(**source)

