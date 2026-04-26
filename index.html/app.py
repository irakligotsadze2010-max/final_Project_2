from flask import Flask, render_template, request, redirect, url_for, flash, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.config['SECRET_KEY'] = 'super-secret-key-change-this'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///store.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# ----------------- მონაცემთა ბაზის მოდელები -----------------
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)

# ----------------- როუტები -----------------
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/auth', methods=['GET'])
def auth():
    return render_template('auth.html')

@app.route('/register', methods=['POST'])
def register():
    name = request.form.get('name')
    email = request.form.get('email')
    password = request.form.get('password')

    user = User.query.filter_by(email=email).first()
    if user:
        flash('ეს ელ. ფოსტა უკვე გამოყენებულია.', 'error')
        return redirect(url_for('auth'))

    hashed_password = generate_password_hash(password, method='scrypt')
    new_user = User(name=name, email=email, password_hash=hashed_password)
    
    db.session.add(new_user)
    db.session.commit()
    
    flash('რეგისტრაცია წარმატებულია! ახლა შეგიძლიათ შეხვიდეთ სისტემაში.', 'success')
    return redirect(url_for('auth'))

@app.route('/login', methods=['POST'])
def login():
    email = request.form.get('email')
    password = request.form.get('password')

    user = User.query.filter_by(email=email).first()

    if user and check_password_hash(user.password_hash, password):
        session['user_id'] = user.id
        session['user_name'] = user.name
        flash(f'მოგესალმებით, {user.name}! თქვენ წარმატებით შეხვედით სისტემაში.', 'success')
        return redirect(url_for('index'))
    else:
        flash('არასწორი ელ. ფოსტა ან პაროლი. გთხოვთ, სცადოთ თავიდან.', 'error')
        return redirect(url_for('auth'))

@app.route('/logout')
def logout():
    session.pop('user_id', None)
    session.pop('user_name', None)
    flash('თქვენ გამოხვედით სისტემიდან.', 'success')
    return redirect(url_for('index'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)

