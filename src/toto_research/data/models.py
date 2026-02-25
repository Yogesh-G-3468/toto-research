"""SQLAlchemy ORM models for the TOTO draws database.

Tables
------
- ``toto_draws`` — one row per historical draw, storing the six winning
  numbers, the additional number, and metadata (draw number, date).

Validation
----------
All number columns (n1–n6, additional) are constrained to the range 1–49.
A ``@validates`` hook ensures winning numbers n1–n6 are distinct within a
single draw instance.
"""

from __future__ import annotations

from datetime import date, datetime
from typing import Any

from sqlalchemy import CheckConstraint, Date, DateTime, Integer, func
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    mapped_column,
    validates,
)


class Base(DeclarativeBase):
    """Shared declarative base for all ORM models."""


class TotoDraw(Base):
    """A single TOTO draw result.

    Attributes
    ----------
    id : int
        Auto-incrementing primary key.
    draw_no : int
        Official draw number (unique, indexed).
    draw_date : date
        Date of the draw (indexed).
    n1 … n6 : int
        The six winning numbers, each in [1, 49].
    additional : int
        The additional (bonus) number, in [1, 49].
    created_at : datetime
        Timestamp when the row was inserted (server-default ``now``).
    """

    __tablename__ = "toto_draws"

    # -- primary key --------------------------------------------------------
    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True
    )

    # -- draw identifiers ---------------------------------------------------
    draw_no: Mapped[int] = mapped_column(
        Integer, unique=True, index=True, nullable=False
    )
    draw_date: Mapped[date] = mapped_column(
        Date, index=True, nullable=False
    )

    # -- winning numbers ----------------------------------------------------
    n1: Mapped[int] = mapped_column(Integer, nullable=False)
    n2: Mapped[int] = mapped_column(Integer, nullable=False)
    n3: Mapped[int] = mapped_column(Integer, nullable=False)
    n4: Mapped[int] = mapped_column(Integer, nullable=False)
    n5: Mapped[int] = mapped_column(Integer, nullable=False)
    n6: Mapped[int] = mapped_column(Integer, nullable=False)
    additional: Mapped[int] = mapped_column(Integer, nullable=False)

    # -- metadata -----------------------------------------------------------
    created_at: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now()
    )

    # -- table-level CHECK constraints (SQLite enforces these) --------------
    __table_args__ = (
        CheckConstraint("n1 BETWEEN 1 AND 49", name="ck_n1_range"),
        CheckConstraint("n2 BETWEEN 1 AND 49", name="ck_n2_range"),
        CheckConstraint("n3 BETWEEN 1 AND 49", name="ck_n3_range"),
        CheckConstraint("n4 BETWEEN 1 AND 49", name="ck_n4_range"),
        CheckConstraint("n5 BETWEEN 1 AND 49", name="ck_n5_range"),
        CheckConstraint("n6 BETWEEN 1 AND 49", name="ck_n6_range"),
        CheckConstraint("additional BETWEEN 1 AND 49", name="ck_add_range"),
    )

    # -- Python-side validation ---------------------------------------------

    @validates("n1", "n2", "n3", "n4", "n5", "n6", "additional")
    def _validate_number(self, key: str, value: Any) -> int:
        """Validate every ball number is in [1, 49] and n1–n6 are distinct.

        Parameters
        ----------
        key : str
            The column name being set.
        value : Any
            The incoming value.

        Returns
        -------
        int
            The validated integer value.

        Raises
        ------
        ValueError
            If the value is outside [1, 49] or duplicates another
            winning number within the same draw.
        """
        value = int(value)

        # Range check — applies to n1–n6 AND additional
        if not 1 <= value <= 49:
            raise ValueError(
                f"{key} must be between 1 and 49, got {value}"
            )

        # Distinctness check — applies only to n1–n6
        if key != "additional":
            winning_cols = ["n1", "n2", "n3", "n4", "n5", "n6"]
            existing: list[int] = []
            for col in winning_cols:
                if col == key:
                    continue
                v = getattr(self, col, None)
                if v is not None:
                    existing.append(int(v))
            if value in existing:
                raise ValueError(
                    f"Duplicate winning number: {key}={value} already "
                    f"appears in {existing}"
                )

        return value

    # -- repr ---------------------------------------------------------------

    def __repr__(self) -> str:
        nums = f"{self.n1},{self.n2},{self.n3},{self.n4},{self.n5},{self.n6}"
        return (
            f"<TotoDraw #{self.draw_no} "
            f"[{nums}]+{self.additional} "
            f"({self.draw_date})>"
        )
