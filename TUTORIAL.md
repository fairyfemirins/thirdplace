# ThirdPlace - Tutorial

This tutorial guides you through setting up and using **ThirdPlace**, an app for discovering and sharing local "third places" — cafes, libraries, parks, and community centers where you can work, study, or relax.

## Prerequisites
- Python 3.6+
- Flask (preinstalled or install via `pip install flask flask-login`)
- SQLite (preinstalled with Python)

## Setup
1. **Clone the repository** (or download the source code):
   ```bash
   git clone https://github.com/fairyfemirins/thirdplace.git
   cd thirdplace
   ```

2. **Run the app**:
   ```bash
   python app.py
   ```

3. **Open the app**:
   - Visit `http://localhost:5000` in your browser.

## Features
### 1. User Authentication
- **Login**: Use the mock credentials:
  - Username: `user1`
  - Password: `password`
- **Logout**: Click "Logout" in the navigation bar.

### 2. Discover Third Places
- Browse a list of nearby third places on the homepage.
- Click "View Details" to see more information about a place.

### 3. Add a Third Place
1. Click "Add a Place" on the homepage.
2. Fill in the place details (name, description, address, latitude, longitude, amenities).
3. Click "Add Place".

### 4. Add a Review
1. Click "View Details" on a place listing.
2. Fill in your rating and comment.
3. Click "Add Review".

## How It Works
- **Database**: SQLite stores users, places, reviews, and photos.
- **Authentication**: Flask-Login manages user sessions.
- **Mock Data**: The app includes mock data for testing.

## Limitations
- **Geolocation**: Mock data for testing (no GPS integration).
- **Photos**: No cloud storage for photos (local storage only).
- **Maps**: Static map images (no interactive maps).

## Future Enhancements
- **Mobile Apps**: iOS/Android support.
- **Interactive Maps**: Google Maps or Mapbox integration.
- **Cloud Storage**: AWS S3 for photo storage.
- **Social Features**: User followings and recommendations.