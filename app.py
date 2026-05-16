from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
import sqlite3
import uuid
import hashlib

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret-key'

# Mock data mode
MOCK_DATA_MODE = True

# Initialize Flask-Login
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# Initialize SQLite database
conn = sqlite3.connect('thirdplace.db', check_same_thread=False)
cursor = conn.cursor()

# Create tables
cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id TEXT PRIMARY KEY,
        username TEXT UNIQUE NOT NULL,
        password_hash TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL
    )
''')

cursor.execute('''
    CREATE TABLE IF NOT EXISTS places (
        id TEXT PRIMARY KEY,
        name TEXT NOT NULL,
        description TEXT,
        address TEXT NOT NULL,
        latitude REAL,
        longitude REAL,
        wifi BOOLEAN DEFAULT FALSE,
        power_outlets BOOLEAN DEFAULT FALSE,
        quiet BOOLEAN DEFAULT FALSE,
        user_id TEXT NOT NULL,
        FOREIGN KEY (user_id) REFERENCES users (id)
    )
''')

cursor.execute('''
    CREATE TABLE IF NOT EXISTS reviews (
        id TEXT PRIMARY KEY,
        place_id TEXT NOT NULL,
        user_id TEXT NOT NULL,
        rating INTEGER CHECK(rating BETWEEN 1 AND 5),
        comment TEXT,
        FOREIGN KEY (place_id) REFERENCES places (id),
        FOREIGN KEY (user_id) REFERENCES users (id)
    )
''')

cursor.execute('''
    CREATE TABLE IF NOT EXISTS photos (
        id TEXT PRIMARY KEY,
        place_id TEXT NOT NULL,
        user_id TEXT NOT NULL,
        photo_url TEXT NOT NULL,
        FOREIGN KEY (place_id) REFERENCES places (id),
        FOREIGN KEY (user_id) REFERENCES users (id)
    )
''')
conn.commit()

# Mock data
if MOCK_DATA_MODE:
    cursor.execute("INSERT OR IGNORE INTO users (id, username, password_hash, email) VALUES (?, ?, ?, ?)",
                  ('1', 'user1', hashlib.sha256('password'.encode()).hexdigest(), 'user1@example.com'))
    
    cursor.execute("""
        INSERT OR IGNORE INTO places (id, name, description, address, latitude, longitude, wifi, power_outlets, quiet, user_id)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, ('1', 'Central Library', 'A quiet place to read and study.', '123 Main St', 40.7128, -74.0060, True, True, True, '1'))
    
    cursor.execute("""
        INSERT OR IGNORE INTO places (id, name, description, address, latitude, longitude, wifi, power_outlets, quiet, user_id)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, ('2', 'Riverside Park', 'A peaceful park by the river.', '456 Park Ave', 40.7128, -73.9960, False, False, True, '1'))
    
    cursor.execute("INSERT OR IGNORE INTO reviews (id, place_id, user_id, rating, comment) VALUES (?, ?, ?, ?, ?)",
                  ('1', '1', '1', 5, 'Great place to study!'))
    
    conn.commit()

# User class for Flask-Login
class User(UserMixin):
    def __init__(self, id, username, password_hash, email):
        self.id = id
        self.username = username
        self.password_hash = password_hash
        self.email = email

@login_manager.user_loader
def load_user(user_id):
    cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    user = cursor.fetchone()
    if user:
        return User(id=user[0], username=user[1], password_hash=user[2], email=user[3])
    return None

# Routes
@app.route('/')
def homepage():
    cursor.execute("SELECT * FROM places")
    places = cursor.fetchall()
    return render_template('index.html', places=places)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        password_hash = hashlib.sha256(password.encode()).hexdigest()
        
        cursor.execute("SELECT * FROM users WHERE username = ? AND password_hash = ?", (username, password_hash))
        user = cursor.fetchone()
        
        if user:
            user_obj = User(id=user[0], username=user[1], password_hash=user[2], email=user[3])
            login_user(user_obj)
            return redirect(url_for('homepage'))
        else:
            flash('Invalid username or password')
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('homepage'))

@app.route('/add_place', methods=['GET', 'POST'])
@login_required
def add_place():
    if request.method == 'POST':
        name = request.form['name']
        description = request.form['description']
        address = request.form['address']
        latitude = request.form['latitude']
        longitude = request.form['longitude']
        wifi = 'wifi' in request.form
        power_outlets = 'power_outlets' in request.form
        quiet = 'quiet' in request.form
        
        cursor.execute("""
            INSERT INTO places (id, name, description, address, latitude, longitude, wifi, power_outlets, quiet, user_id)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (str(uuid.uuid4()), name, description, address, latitude, longitude, wifi, power_outlets, quiet, current_user.id))
        conn.commit()
        return redirect(url_for('homepage'))
    return render_template('add_place.html')

@app.route('/place/<place_id>')
def place_details(place_id):
    cursor.execute("SELECT * FROM places WHERE id = ?", (place_id,))
    place = cursor.fetchone()
    
    cursor.execute("SELECT * FROM reviews WHERE place_id = ?", (place_id,))
    reviews = cursor.fetchall()
    
    return render_template('place.html', place=place, reviews=reviews)

@app.route('/add_review/<place_id>', methods=['POST'])
@login_required
def add_review(place_id):
    rating = request.form['rating']
    comment = request.form['comment']
    
    cursor.execute("INSERT INTO reviews (id, place_id, user_id, rating, comment) VALUES (?, ?, ?, ?, ?)",
                  (str(uuid.uuid4()), place_id, current_user.id, rating, comment))
    conn.commit()
    return redirect(url_for('place_details', place_id=place_id))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)