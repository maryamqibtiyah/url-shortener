from flask import Flask, request, redirect, jsonify, render_template_string
import sqlite3
import string
import random
from datetime import datetime

app = Flask(__name__)
DATABASE = 'urls.db'

# HTML template for the home page
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>URL Shortener</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 600px; margin: 50px auto; padding: 20px; }
        input[type="text"] { width: 100%; padding: 10px; margin: 10px 0; box-sizing: border-box; }
        button { background-color: #4CAF50; color: white; padding: 10px 20px; border: none; cursor: pointer; }
        button:hover { background-color: #45a049; }
        .result { margin-top: 20px; padding: 15px; background-color: #f0f0f0; border-radius: 5px; }
        .error { color: red; }
    </style>
</head>
<body>
    <h1>URL Shortener</h1>
    <form id="shortenForm">
        <input type="text" id="urlInput" placeholder="Enter your long URL here" required>
        <button type="submit">Shorten URL</button>
    </form>
    <div id="result" class="result" style="display:none;"></div>
    
    <script>
        document.getElementById('shortenForm').onsubmit = async (e) => {
            e.preventDefault();
            const url = document.getElementById('urlInput').value;
            const response = await fetch('/shorten', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({url: url})
            });
            const data = await response.json();
            const resultDiv = document.getElementById('result');
            resultDiv.style.display = 'block';
            if (data.short_url) {
                resultDiv.innerHTML = `
                    <strong>Success!</strong><br>
                    Short URL: <a href="${data.short_url}" target="_blank">${data.short_url}</a><br>
                    <small>Original: ${data.original_url}</small>
                `;
                resultDiv.className = 'result';
            } else {
                resultDiv.innerHTML = `<span class="error">Error: ${data.error}</span>`;
            }
        };
    </script>
</body>
</html>
'''

def init_db():
    """Initialize the database"""
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS urls (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            original_url TEXT NOT NULL,
            short_code TEXT UNIQUE NOT NULL,
            clicks INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def generate_short_code(length=6):
    """Generate a random short code"""
    characters = string.ascii_letters + string.digits
    while True:
        short_code = ''.join(random.choice(characters) for _ in range(length))
        # Check if code already exists
        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()
        cursor.execute('SELECT id FROM urls WHERE short_code = ?', (short_code,))
        if cursor.fetchone() is None:
            conn.close()
            return short_code
        conn.close()

@app.route('/')
def home():
    """Display the home page with URL shortening form"""
    return render_template_string(HTML_TEMPLATE)

@app.route('/shorten', methods=['POST'])
def shorten_url():
    """Create a shortened URL"""
    data = request.get_json()
    
    if not data or 'url' not in data:
        return jsonify({'error': 'URL is required'}), 400
    
    original_url = data['url']
    
    # Basic URL validation
    if not original_url.startswith(('http://', 'https://')):
        return jsonify({'error': 'Invalid URL format. Must start with http:// or https://'}), 400
    
    # Generate short code
    short_code = generate_short_code()
    
    # Save to database
    try:
        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO urls (original_url, short_code) VALUES (?, ?)',
            (original_url, short_code)
        )
        conn.commit()
        conn.close()
        
        short_url = request.host_url + short_code
        return jsonify({
            'short_url': short_url,
            'short_code': short_code,
            'original_url': original_url
        }), 201
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/<short_code>')
def redirect_to_url(short_code):
    """Redirect to the original URL and increment click count"""
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    cursor.execute('SELECT original_url FROM urls WHERE short_code = ?', (short_code,))
    result = cursor.fetchone()
    
    if result:
        original_url = result[0]
        # Increment click count
        cursor.execute('UPDATE urls SET clicks = clicks + 1 WHERE short_code = ?', (short_code,))
        conn.commit()
        conn.close()
        return redirect(original_url)
    else:
        conn.close()
        return jsonify({'error': 'Short code not found'}), 404

@app.route('/stats/<short_code>')
def get_stats(short_code):
    """Get statistics for a shortened URL"""
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    cursor.execute(
        'SELECT original_url, short_code, clicks, created_at FROM urls WHERE short_code = ?',
        (short_code,)
    )
    result = cursor.fetchone()
    conn.close()
    
    if result:
        return jsonify({
            'original_url': result[0],
            'short_code': result[1],
            'clicks': result[2],
            'created_at': result[3],
            'short_url': request.host_url + result[1]
        })
    else:
        return jsonify({'error': 'Short code not found'}), 404

@app.route('/api/all')
def get_all_urls():
    """Get all shortened URLs (for testing/demo purposes)"""
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute('SELECT original_url, short_code, clicks, created_at FROM urls ORDER BY created_at DESC')
    results = cursor.fetchall()
    conn.close()
    
    urls = []
    for row in results:
        urls.append({
            'original_url': row[0],
            'short_code': row[1],
            'clicks': row[2],
            'created_at': row[3],
            'short_url': request.host_url + row[1]
        })
    
    return jsonify({'urls': urls, 'count': len(urls)})

if __name__ == '__main__':
    init_db()
    app.run(debug=True, port=5000)