from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float
from sqlalchemy import DateTime
from sqlalchemy import Text

from storage.relational.postgres import Base
from sqlalchemy import Column, Integer, String

from storage.relational.postgres import Base
class Signal(Base):
    __tablename__ = "signals"

    id = Column(Integer, primary_key=True, index=True)
    text = Column(String)


    id = Column(Integer, primary_key=True, index=True)

    text = Column(Text)

    source = Column(String)

    country = Column(String)

    language = Column(String)

    sentiment = Column(String)

    risk_score = Column(Float, default=0.0)

    engagement = Column(Integer, default=0)

    url = Column(Text)

    embedding_id = Column(String)

    created_at = Column(DateTime)
