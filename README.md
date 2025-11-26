# URL Shortener

A simple yet functional URL shortening service built with Python and Flask. This application allows users to convert long URLs into short, easy-to-share links and tracks click statistics.

## Features

- **URL Shortening**: Convert long URLs into short 6-character codes
- **Redirection**: Shortened URLs automatically redirect to the original link
- **Click Tracking**: Monitor how many times each shortened URL has been accessed
- **Statistics API**: Retrieve detailed statistics for any shortened URL
- **Web Interface**: User-friendly form for creating shortened URLs
- **RESTful API**: JSON endpoints for programmatic access

## Tech Stack

- **Backend**: Python 3.x, Flask
- **Database**: SQLite
- **Frontend**: HTML, CSS, JavaScript

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/url-shortener.git
cd url-shortener
```

2. Create and activate a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run the application:
```bash
python app.py
```

The application will be available at `http://localhost:5000`

## API Endpoints

### 1. Shorten URL
**POST** `/shorten`

Request body:
```json
{
  "url": "https://www.example.com/very/long/url"
}
```

Response:
```json
{
  "short_url": "http://localhost:5000/abc123",
  "short_code": "abc123",
  "original_url": "https://www.example.com/very/long/url"
}
```

### 2. Redirect to Original URL
**GET** `/<short_code>`

Redirects to the original URL and increments click count.

### 3. Get URL Statistics
**GET** `/stats/<short_code>`

Response:
```json
{
  "original_url": "https://www.example.com/very/long/url",
  "short_code": "abc123",
  "clicks": 42,
  "created_at": "2025-11-26 20:30:00",
  "short_url": "http://localhost:5000/abc123"
}
```

### 4. List All URLs
**GET** `/api/all`

Returns all shortened URLs with their statistics.

## Usage Examples

### Using the Web Interface
1. Open `http://localhost:5000` in your browser
2. Enter a long URL in the form
3. Click "Shorten URL"
4. Copy and share your shortened URL

### Using cURL

Shorten a URL:
```bash
curl -X POST http://localhost:5000/shorten \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.example.com"}'
```

Get statistics:
```bash
curl http://localhost:5000/stats/abc123
```

## Project Structure
```
url-shortener/
│
├── app.py              # Main application file
├── requirements.txt    # Python dependencies
├── README.md          # Project documentation
├── .gitignore         # Git ignore file
└── urls.db            # SQLite database (created automatically)
```

## What I Learned

- Building RESTful APIs with Flask
- Database design and SQLite operations
- Input validation and error handling
- Creating user-friendly web interfaces
- URL routing and HTTP methods

## Future Enhancements

- Custom short codes (user-defined aliases)
- Expiration dates for URLs
- User authentication and dashboard
- QR code generation
- Analytics with charts

## Author

[Your Name] - Aspiring Backend Developer# URL Shortener

A simple yet functional URL shortening service built with Python and Flask. This application allows users to convert long URLs into short, easy-to-share links and tracks click statistics.

## Features

- **URL Shortening**: Convert long URLs into short 6-character codes
- **Redirection**: Shortened URLs automatically redirect to the original link
- **Click Tracking**: Monitor how many times each shortened URL has been accessed
- **Statistics API**: Retrieve detailed statistics for any shortened URL
- **Web Interface**: User-friendly form for creating shortened URLs
- **RESTful API**: JSON endpoints for programmatic access

## Tech Stack

- **Backend**: Python 3.x, Flask
- **Database**: SQLite
- **Frontend**: HTML, CSS, JavaScript

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/url-shortener.git
cd url-shortener
```

2. Create and activate a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run the application:
```bash
python app.py
```

The application will be available at `http://localhost:5000`

## API Endpoints

### 1. Shorten URL
**POST** `/shorten`

Request body:
```json
{
  "url": "https://www.example.com/very/long/url"
}
```

Response:
```json
{
  "short_url": "http://localhost:5000/abc123",
  "short_code": "abc123",
  "original_url": "https://www.example.com/very/long/url"
}
```

### 2. Redirect to Original URL
**GET** `/<short_code>`

Redirects to the original URL and increments click count.

### 3. Get URL Statistics
**GET** `/stats/<short_code>`

Response:
```json
{
  "original_url": "https://www.example.com/very/long/url",
  "short_code": "abc123",
  "clicks": 42,
  "created_at": "2025-11-26 20:30:00",
  "short_url": "http://localhost:5000/abc123"
}
```

### 4. List All URLs
**GET** `/api/all`

Returns all shortened URLs with their statistics.

## Usage Examples

### Using the Web Interface
1. Open `http://localhost:5000` in your browser
2. Enter a long URL in the form
3. Click "Shorten URL"
4. Copy and share your shortened URL

### Using cURL

Shorten a URL:
```bash
curl -X POST http://localhost:5000/shorten \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.example.com"}'
```

Get statistics:
```bash
curl http://localhost:5000/stats/abc123
```

## Project Structure
```
url-shortener/
│
├── app.py              # Main application file
├── requirements.txt    # Python dependencies
├── README.md          # Project documentation
├── .gitignore         # Git ignore file
└── urls.db            # SQLite database (created automatically)
```

## What I Learned

- Building RESTful APIs with Flask
- Database design and SQLite operations
- Input validation and error handling
- Creating user-friendly web interfaces
- URL routing and HTTP methods

## Future Enhancements

- Custom short codes (user-defined aliases)
- Expiration dates for URLs
- User authentication and dashboard
- QR code generation
- Analytics with charts

## Author

[Your Name] - Aspiring Backend Developer