# ThirdPlace

**ThirdPlace** is an app for discovering and sharing local "third places" — cafes, libraries, parks, and community centers where people can work, study, or relax outside of home and work. Find hidden gems, read reviews, and filter by amenities like Wi-Fi, power outlets, and quietness.

## Features
- **Discover Third Places**: Browse a map or list of nearby third places.
- **User Reviews**: Read and write reviews with ratings.
- **Amenity Filters**: Filter by Wi-Fi, power outlets, quietness, and more.
- **Photos**: Upload and view photos of third places.
- **Mock Data Mode**: Test the app offline with mock data.

## Technical Architecture
- **Backend**: Python + Flask
- **Database**: SQLite
- **Frontend**: Bootstrap
- **Authentication**: Flask-Login

## Setup
1. Clone the repository:
   ```bash
   git clone https://github.com/fairyfemirins/thirdplace.git
   cd thirdplace
   ```
2. Set up a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # Linux/Mac
   # OR
   venv\Scripts\activate  # Windows
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the app:
   ```bash
   python app.py
   ```
5. Open `http://localhost:5000` in your browser.

## License
MIT