from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """
       Shared SQLAlchemy Base class.
       All ORM models must inherit from this class.
    """

    pass