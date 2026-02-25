"""Data ingestion and storage utilities.

Public API
----------
- :class:`~toto_research.data.models.TotoDraw` — ORM model for a draw.
- :func:`~toto_research.data.db.get_engine` — SQLAlchemy engine factory.
- :func:`~toto_research.data.db.init_db` — Create all tables (idempotent).
- :func:`~toto_research.data.db.get_session` — Transactional session context manager.
"""

from toto_research.data.db import get_engine, get_session, init_db
from toto_research.data.models import TotoDraw

__all__ = ["TotoDraw", "get_engine", "get_session", "init_db"]
