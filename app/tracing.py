from __future__ import annotations

import os
from typing import Any

from dotenv import load_dotenv

load_dotenv()
os.environ.setdefault("LANGFUSE_TRACING_ENVIRONMENT", os.getenv("APP_ENV", "dev"))
LANGFUSE_AVAILABLE = False

try:
    from langfuse import get_client, observe

    class _LangfuseContext:
        def update_current_trace(self, **kwargs: Any) -> None:
            get_client().update_current_trace(**kwargs)

        def update_current_observation(self, **kwargs: Any) -> None:
            get_client().update_current_generation(**kwargs)

        def flush(self) -> None:
            get_client().flush()

    langfuse_context = _LangfuseContext()
    LANGFUSE_AVAILABLE = True
except Exception:  # pragma: no cover
    def observe(*args: Any, **kwargs: Any):
        def decorator(func):
            return func
        return decorator

    class _DummyContext:
        def update_current_trace(self, **kwargs: Any) -> None:
            return None

        def update_current_observation(self, **kwargs: Any) -> None:
            return None

        def flush(self) -> None:
            return None

    langfuse_context = _DummyContext()


def tracing_enabled() -> bool:
    return (
        LANGFUSE_AVAILABLE
        and bool(os.getenv("LANGFUSE_PUBLIC_KEY") and os.getenv("LANGFUSE_SECRET_KEY"))
        and os.getenv("LANGFUSE_TRACING_ENABLED", "True").lower() not in {"false", "0"}
    )
