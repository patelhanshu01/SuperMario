from flask import Flask, render_template, jsonify, send_from_directory
import os
from datetime import datetime

app = Flask(__name__)

# Path to screenshots directory
SCREENSHOT_DIR = 'screenshots'

@app.route('/')
def index():
    """Render the main page"""
    try:
        return render_template('index.html')
    except Exception as e:
        return f"Error loading page: {str(e)}<br>Make sure index.html is in the templates folder!", 500

@app.route('/api/screenshots')
def get_screenshots():
    """API endpoint to get list of all screenshots"""
    try:
        if not os.path.exists(SCREENSHOT_DIR):
            print(f"Screenshots directory not found: {os.path.abspath(SCREENSHOT_DIR)}")
            return jsonify({'screenshots': []})
        
        # Get all PNG files from screenshots directory
        files = [f for f in os.listdir(SCREENSHOT_DIR) if f.endswith('.png')]
        print(f"Found {len(files)} screenshot files")
        
        # Sort by modification time (newest first)
        files.sort(key=lambda x: os.path.getmtime(os.path.join(SCREENSHOT_DIR, x)), reverse=True)
        
        # Create list with file info
        screenshots = []
        for filename in files:
            filepath = os.path.join(SCREENSHOT_DIR, filename)
            mod_time = os.path.getmtime(filepath)
            screenshots.append({
                'filename': filename,
                'url': f'/screenshots/{filename}',
                'timestamp': datetime.fromtimestamp(mod_time).strftime('%Y-%m-%d %H:%M:%S')
            })
        
        return jsonify({'screenshots': screenshots})
    except Exception as e:
        print(f"Error in get_screenshots: {str(e)}")
        return jsonify({'error': str(e), 'screenshots': []}), 500

@app.route('/api/latest')
def get_latest():
    """API endpoint to get the latest screenshot"""
    try:
        if not os.path.exists(SCREENSHOT_DIR):
            return jsonify({'screenshot': None})
        
        files = [f for f in os.listdir(SCREENSHOT_DIR) if f.endswith('.png')]
        
        if not files:
            return jsonify({'screenshot': None})
        
        # Get most recent file
        latest_file = max(files, key=lambda x: os.path.getmtime(os.path.join(SCREENSHOT_DIR, x)))
        filepath = os.path.join(SCREENSHOT_DIR, latest_file)
        mod_time = os.path.getmtime(filepath)
        
        screenshot = {
            'filename': latest_file,
            'url': f'/screenshots/{latest_file}',
            'timestamp': datetime.fromtimestamp(mod_time).strftime('%Y-%m-%d %H:%M:%S')
        }
        
        return jsonify({'screenshot': screenshot})
    except Exception as e:
        print(f"Error in get_latest: {str(e)}")
        return jsonify({'error': str(e), 'screenshot': None}), 500

@app.route('/screenshots/<filename>')
def serve_screenshot(filename):
    """Serve screenshot files"""
    try:
        print(f"Serving screenshot: {filename}")
        return send_from_directory(SCREENSHOT_DIR, filename)
    except Exception as e:
        print(f"Error serving screenshot {filename}: {str(e)}")
        return jsonify({'error': str(e)}), 404

if __name__ == '__main__':
    # Create screenshots directory if it doesn't exist
    if not os.path.exists(SCREENSHOT_DIR):
        os.makedirs(SCREENSHOT_DIR)
        print(f"✅ Created screenshots directory: {os.path.abspath(SCREENSHOT_DIR)}")
    else:
        print(f"✅ Screenshots directory exists: {os.path.abspath(SCREENSHOT_DIR)}")
    
    # Check for existing screenshots
    if os.path.exists(SCREENSHOT_DIR):
        existing = [f for f in os.listdir(SCREENSHOT_DIR) if f.endswith('.png')]
        print(f"📸 Found {len(existing)} existing screenshots")
    
    print("\n" + "=" * 60)
    print("🎮 Super Mario Bros Screenshot Server")
    print("=" * 60)
    print(f"📁 Screenshot Directory: {os.path.abspath(SCREENSHOT_DIR)}")
    print(f"📂 Templates Directory: {os.path.abspath('templates')}")
    print(f"🌐 Server URL: http://localhost:5001")
    print(f"🔄 API Endpoint: http://localhost:5001/api/screenshots")
    print("=" * 60)
    print("\n✅ Server is running... Press Ctrl+C to stop")
    print("💡 Open http://localhost:5001 in your browser\n")
    
    app.run(debug=True, host='0.0.0.0', port=5001)