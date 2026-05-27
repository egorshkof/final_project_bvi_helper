import sqlalchemy
from .db_session import SqlAlchemyBase


class Olymps(SqlAlchemyBase):
    __tablename__ = 'olymps'

    id = sqlalchemy.Column(sqlalchemy.Integer,
                           primary_key=True, autoincrement=True)
    rs_num = sqlalchemy.Column(sqlalchemy.Integer, nullable=True)  # номер в перечне РСОШ
    name = sqlalchemy.Column(sqlalchemy.String, nullable=False)

    profile = sqlalchemy.Column(sqlalchemy.String, nullable=True)
    ege_profile = sqlalchemy.Column(sqlalchemy.String, nullable=False)
    level = sqlalchemy.Column(sqlalchemy.Integer, nullable=False)
