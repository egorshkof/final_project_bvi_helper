from flask import Flask, render_template, redirect
from data import db_session
from data.benefits import Benefits
from data.specialities import Specialities
from data.olymps import Olymps
from forms.user import SearchForm
from config import secret
import sqlalchemy as sa
from sqlalchemy import or_

app = Flask(__name__)
app.config['SECRET_KEY'] = secret


@app.route("/")
@app.route('/search', methods=['GET', 'POST'])
def search():
    form = SearchForm()
    db_sess = db_session.create_session()

    raw_olympiads = (db_sess.query(Olymps.name).join(
        Benefits, Benefits.olymp_id == Olymps.id
    ).distinct().all())
    olympiads = sorted([(name[0], name[0]) for name in raw_olympiads])

    raw_subjects = (db_sess.query(Olymps.profile).join(
        Benefits, Benefits.olymp_id == Olymps.id
    ).distinct().all())
    unique_subjects = sorted(list(set(s[0].strip() for s in raw_subjects if s[0])))
    subjects_choices = [(s, s) for s in unique_subjects]

    form.olympiad.choices = olympiads
    form.subject.choices = subjects_choices

    if form.validate_on_submit():
        ol_name = form.olympiad.data
        subj = form.subject.data
        class_ = int(form.clas.data)
        diplom = form.diplom.data

        query = (db_sess.query(Benefits, Specialities, Olymps).join(
            Specialities, Specialities.id == Benefits.spec_id
        ).join(
            Olymps, Benefits.olymp_id == Olymps.id
        ).filter(
            Olymps.name == ol_name,
            Benefits.class_ == class_,
            sa.func.trim(Olymps.profile) == subj
        ))

        if diplom == 'pobed':
            query = query.filter(or_(
                Benefits.bvi_pobed == sa.true(),
                Benefits.ege_100_pobed == sa.true()
            ))
        else:
            query = query.filter(or_(
                Benefits.bvi_priz == sa.true(),
                Benefits.ege_100_priz == sa.true()
            ))

        results = query.all()
        search_params = {
            'olympiad': ol_name,
            'subject': subj,
            'class_': class_,
            'diplom': diplom
        }

        return render_template('results.html', results=results, search_params=search_params)

    return render_template('search.html', form=form)


if __name__ == '__main__':
    db_session.global_init("db/bvi.db")
    app.run(port=8080, host='127.0.0.1')
