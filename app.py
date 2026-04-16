from flask import Flask, render_template, redirect, url_for,flash
from models import db,User
from forms import RegisterForm


app = Flask(__name__)
app.config['SECRET_KEY'] = '1234secret'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'

#Initialize database

db.init_app(app)

with app.app_context():
    db.create_all()

@app.route('/')
def home():
    return redirect(url_for('register'))

@app.route('/register',methods=['GET','POST'])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        user = User(
            username = form.username.data,
            email = form.email.data,
            password = form.password.data,
        )

        db.session.add(user)
        db.session.commit()
        flash('You have successfully registered!', 'success')
        return redirect(url_for('register'))
    return render_template('register.html',form=form)

if __name__ == '__main__':
    app.run(debug=True)