import sqlalchemy
from .db_session import SqlAlchemyBase


class Benefits(SqlAlchemyBase):
    __tablename__ = 'benefits'

    id = sqlalchemy.Column(sqlalchemy.Integer,
                           primary_key=True, autoincrement=True)
    year = sqlalchemy.Column(sqlalchemy.Integer, nullable=True)
    university = sqlalchemy.Column(sqlalchemy.String, nullable=False)
    spec_id = sqlalchemy.Column(sqlalchemy.Integer, nullable=True)
    olymp_id = sqlalchemy.Column(sqlalchemy.Integer, nullable=False)
    class_ = sqlalchemy.Column(sqlalchemy.Integer, nullable=False)
    bvi_pobed = sqlalchemy.Column(sqlalchemy.Boolean)
    bvi_priz = sqlalchemy.Column(sqlalchemy.Boolean)
    ege_100_pobed = sqlalchemy.Column(sqlalchemy.Boolean)
    ege_100_priz = sqlalchemy.Column(sqlalchemy.Boolean)
    conf = sqlalchemy.Column(sqlalchemy.Integer)



