# IP Geolocation Tracker

A Flask web application that tracks and displays geolocation information for IP addresses using the ip-api.com service.

## Features
- Real-time IP geolocation tracking
- Interactive map visualization using Leaflet.js
- Clean and responsive user interface
- RESTful API endpoint for geolocation data
- Error handling for invalid IPs and API failures

## Project Structure

```
ip-geotracker/
├── src/                    # Application source code
│   ├── app.py             # Application factory
│   ├── services/          # Business logic
│   │   └── geolocation.py # IP geolocation service
│   ├── routes/            # URL route definitions
│   │   └── main.py        # Main application routes
│   └── config/            # Configuration settings
│       └── settings.py    # App configuration
├── static/                
│   ├── css/              # Stylesheets
│   │   └── style.css     # Main stylesheet
│   └── js/               # JavaScript files
│       └── script.js     # Main JavaScript file
├── templates/             # HTML templates
│   └── index.html        # Main application page
├── tests/                # Test files
├── .gitignore           # Git ignore file
└── requirements.txt      # Project dependencies
```

## Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Git (optional, for version control)

## Installation and Setup

1. Clone the repository (if using Git):
   ```bash
   git clone <repository-url>
   cd ip-geotracker
   ```

   Or download and extract the project to your desired location.

2. Create a virtual environment:
   ```bash
   # Windows
   python -m venv venv
   
   # Linux/macOS
   python3 -m venv venv
   ```

3. Activate the virtual environment:
   ```bash
   # Windows (PowerShell)
   .\venv\Scripts\Activate.ps1
   
   # Windows (Command Prompt)
   .\venv\Scripts\activate.bat
   
   # Linux/macOS
   source venv/bin/activate
   ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

1. Make sure your virtual environment is activated (you should see `(venv)` in your terminal prompt)

2. Run the application:
   ```bash
   python -m src.app
   ```

3. Open your web browser and navigate to:
   ```
   http://127.0.0.1:5000
   ```

## Usage

1. Enter an IP address in the input field
2. Click "Track" to get geolocation information
3. The results will be displayed on the map and in the results section

## Development Guide

To modify the application:

- Frontend changes:
  - Edit `templates/index.html` for HTML structure
  - Edit `static/css/style.css` for styling
  - Edit `static/js/script.js` for client-side functionality

- Backend changes:
  - Edit `src/routes/main.py` for route handling
  - Edit `src/services/geolocation.py` for business logic
  - Edit `src/config/settings.py` for configuration

## API Endpoints

- `GET /`: Main application page
- `POST /track`: Get geolocation data for an IP address
  - Request body: `ip` (form data)
  - Response: JSON with geolocation data

## Production Deployment

For production deployment:

1. Set appropriate configuration in `src/config/settings.py`
2. Use a production-grade WSGI server (e.g., Gunicorn)
3. Set `DEBUG = False` in configuration
4. Use appropriate security headers
5. Consider using environment variables for sensitive settings

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
