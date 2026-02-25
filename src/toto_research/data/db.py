"""Database engine, session management, and initialization.

Usage
-----
::

    from toto_research.data.db import init_db, get_session

    init_db()                        # create tables (idempotent)

    with get_session() as session:   # auto-commit / rollback
        session.add(draw)
"""

from __future__ import annotations

from contextlib import contextmanager
from pathlib import Path
from typing import Generator

from sqlalchemy import Engine, create_engine
from sqlalchemy.orm import Session, sessionmaker

from toto_research.data.models import Base

# Module-level engine cache so repeated calls reuse the same engine.
_engine: Engine | None = None
_SessionFactory: sessionmaker[Session] | None = None

# Default database path relative to the project root.
_DEFAULT_DB_PATH = Path("data/toto.db")


def get_engine(db_path: str | Path = _DEFAULT_DB_PATH) -> Engine:
    """Return a SQLAlchemy :class:`~sqlalchemy.Engine` for a SQLite database.

    The engine is created once and cached at module level. Subsequent
    calls with the **same** *db_path* reuse the cached engine.

    Parameters
    ----------
    db_path : str | Path
        Filesystem path to the SQLite database file. Parent directories
        are created automatically if they don't exist.

    Returns
    -------
    Engine
        A configured SQLAlchemy engine.
    """
    global _engine  # noqa: PLW0603

    db_path = Path(db_path)
    db_path.parent.mkdir(parents=True, exist_ok=True)

    if _engine is None:
        _engine = create_engine(
            f"sqlite:///{db_path}",
            echo=False,
            future=True,
        )
    return _engine


def init_db(db_path: str | Path = _DEFAULT_DB_PATH) -> None:
    """Create all tables defined by the ORM models (idempotent).

    Parameters
    ----------
    db_path : str | Path
        Filesystem path to the SQLite database file.
    """
    engine = get_engine(db_path)
    Base.metadata.create_all(engine)


@contextmanager
def get_session(
    db_path: str | Path = _DEFAULT_DB_PATH,
) -> Generator[Session, None, None]:
    """Provide a transactional database session via a context manager.

    On successful exit the session is **committed**; on exception it is
    **rolled back**. The session is always **closed** on exit.

    Parameters
    ----------
    db_path : str | Path
        Filesystem path to the SQLite database file.

    Yields
    ------
    Session
        A SQLAlchemy ORM session.

    Examples
    --------
    >>> with get_session() as session:
    ...     session.add(draw)
    """
    global _SessionFactory  # noqa: PLW0603

    engine = get_engine(db_path)

    if _SessionFactory is None:
        _SessionFactory = sessionmaker(bind=engine, expire_on_commit=False)

    session = _SessionFactory()
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()
