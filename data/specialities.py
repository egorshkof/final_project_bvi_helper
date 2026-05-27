import sqlalchemy
from sqlalchemy import orm
from .db_session import SqlAlchemyBase


class Specialities(SqlAlchemyBase):
    __tablename__ = 'specialities'

    id = sqlalchemy.Column(sqlalchemy.Integer, primary_key=True)
    speciality = sqlalchemy.Column(sqlalchemy.String, nullable=False)
