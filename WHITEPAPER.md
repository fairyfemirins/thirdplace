# ThirdPlace - Technical Whitepaper

## 1. Problem Statement
People increasingly seek "third places" — spaces outside of home and work where they can work, study, or relax. However, discovering these places is difficult due to:
- **Lack of centralized information**: Reviews and details are scattered across Google Maps, Yelp, and local forums.
- **No community-driven curation**: Existing platforms focus on businesses, not community spaces.
- **Limited filters**: Users cannot filter by amenities like Wi-Fi, power outlets, or quietness.

## 2. Solution
**ThirdPlace** is an app for discovering and sharing local third places. It focuses on:
- **Community-Driven Reviews**: Users share their experiences and photos.
- **Amenity Filters**: Filter by Wi-Fi, power outlets, quietness, and more.
- **Local Focus**: Prioritize non-commercial spaces like libraries, parks, and community centers.

## 3. Technical Design
### 3.1. Backend
- **Framework**: Flask (Python)
- **Database**: SQLite (for storing users, places, reviews, and photos)
- **Authentication**: Flask-Login

### 3.2. Frontend
- **Framework**: Bootstrap (HTML/CSS/JS)
- **Pages**:
  - **Homepage**: Map and list of nearby third places.
  - **Place Details**: View place details, reviews, and photos.
  - **Add Place**: Form to add a new third place.
  - **Dashboard**: User profile and contributions.

### 3.3. Database Schema
```sql
CREATE TABLE users (
    id TEXT PRIMARY KEY,
    username TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL
);

CREATE TABLE places (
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
);

CREATE TABLE reviews (
    id TEXT PRIMARY KEY,
    place_id TEXT NOT NULL,
    user_id TEXT NOT NULL,
    rating INTEGER CHECK(rating BETWEEN 1 AND 5),
    comment TEXT,
    FOREIGN KEY (place_id) REFERENCES places (id),
    FOREIGN KEY (user_id) REFERENCES users (id)
);

CREATE TABLE photos (
    id TEXT PRIMARY KEY,
    place_id TEXT NOT NULL,
    user_id TEXT NOT NULL,
    photo_url TEXT NOT NULL,
    FOREIGN KEY (place_id) REFERENCES places (id),
    FOREIGN KEY (user_id) REFERENCES users (id)
);
```

### 3.4. Amenity Filters
- **Approach**: Store amenities as boolean fields in the `places` table.
- **Fallback**: Mock data mode for offline testing.

## 4. Implementation
### 4.1. Backend Logic
```python
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
import sqlite3
import uuid

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret-key'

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

# Routes
@app.route('/')
def homepage():
    cursor.execute("SELECT * FROM places")
    places = cursor.fetchall()
    return render_template('index.html', places=places)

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
```

### 4.2. Frontend Templates
- **Homepage (`templates/index.html`)**: Map and list of nearby third places.
- **Place Details (`templates/place.html`)**: View place details, reviews, and photos.
- **Add Place (`templates/add_place.html`)**: Form to add a new third place.
- **Dashboard (`templates/dashboard.html`)**: User profile and contributions.

## 5. Limitations
- **Geolocation**: Mock data for testing (no GPS integration).
- **Photos**: No cloud storage for photos (local storage only).
- **Maps**: Static map images (no interactive maps).

## 6. Future Work
- **Mobile Apps**: iOS/Android support.
- **Interactive Maps**: Google Maps or Mapbox integration.
- **Cloud Storage**: AWS S3 for photo storage.
- **Social Features**: User followings and recommendations.