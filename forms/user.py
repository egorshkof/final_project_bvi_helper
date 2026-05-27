from flask_wtf import FlaskForm
from wtforms import SubmitField, SelectField


class SearchForm(FlaskForm):
    olympiad = SelectField('Выберите олимпиаду')
    subject = SelectField('Выберите предмет')
    clas = SelectField("Выберите класс участия", choices=[('10', '10'), ('11', '11')])
    diplom = SelectField("Выберите уровень диплома",
                         choices=[('priz', 'Призёр'), ('pobed', 'Победитель')])
    submit = SubmitField('Искать')
