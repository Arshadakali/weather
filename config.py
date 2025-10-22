# Configuration file for Weather App
# Store your API keys and other configuration settings here

# OpenWeatherMap API Configuration
OPENWEATHERMAP_API_KEY = "8da1154b7ae5761a1c7c3f5716fd35ef"  # Your OpenWeatherMap API key
OPENWEATHERMAP_BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

# Application Settings
DEFAULT_CITY = "Islamabad"
TEMPERATURE_UNIT = "metric"  # Options: metric (Celsius), imperial (Fahrenheit), kelvin

# Popular Cities for Dropdown
POPULAR_CITIES = [
    "London", "New York", "Tokyo", "Paris", "Sydney", "Dubai", "Singapore", 
    "Los Angeles", "Chicago", "Toronto", "Berlin", "Madrid", "Rome", "Amsterdam",
    "Barcelona", "Vienna", "Prague", "Budapest", "Warsaw", "Stockholm",
    "Copenhagen", "Oslo", "Helsinki", "Zurich", "Geneva", "Brussels", "Lisbon",
    "Athens", "Istanbul", "Moscow", "St. Petersburg", "Kiev", "Bucharest",
    "Sofia", "Zagreb", "Ljubljana", "Bratislava", "Tallinn", "Riga", "Vilnius",
    "Mumbai", "Delhi", "Bangalore", "Chennai", "Kolkata", "Hyderabad", "Pune",
    "Beijing", "Shanghai", "Hong Kong", "Seoul", "Bangkok", "Jakarta", "Manila",
    "Kuala Lumpur", "Ho Chi Minh City", "Hanoi", "Phnom Penh", "Yangon",
    "Cairo", "Lagos", "Nairobi", "Cape Town", "Johannesburg", "Casablanca",
    "Mexico City", "São Paulo", "Rio de Janeiro", "Buenos Aires", "Lima",
    "Santiago", "Bogotá", "Caracas", "Quito", "La Paz", "Montevideo",
    "Miami", "Las Vegas", "San Francisco", "Seattle", "Boston", "Washington",
    "Philadelphia", "Atlanta", "Houston", "Dallas", "Phoenix", "Denver",
    "Vancouver", "Montreal", "Calgary", "Ottawa", "Winnipeg", "Quebec City",
    "Karachi", "Lahore", "Islamabad", "Faisalabad", "Rawalpindi", "Multan", "Peshawar"
]
UPDATE_INTERVAL = 30000  # Time update interval in milliseconds (30 seconds)

# UI Configuration
WINDOW_WIDTH = 500
WINDOW_HEIGHT = 600
BACKGROUND_COLOR = "#2c3e50"
TEXT_COLOR = "#ecf0f1"
BUTTON_COLOR = "#3498db"
BUTTON_HOVER_COLOR = "#2980b9"

# Weather Icon Configuration (Unicode symbols)
WEATHER_ICONS = {
    "clear": "☀️",
    "clouds": "☁️",
    "rain": "🌧️",
    "drizzle": "🌦️",
    "thunderstorm": "⛈️",
    "snow": "❄️",
    "mist": "🌫️",
    "fog": "🌫️",
    "haze": "🌫️",
    "dust": "🌪️",
    "sand": "🌪️",
    "ash": "🌋",
    "squall": "💨",
    "tornado": "🌪️"
}

# Temperature color coding
TEMP_COLORS = {
    "very_cold": "#3498db",    # Blue for < 0°C
    "cold": "#5dade2",        # Light blue for 0-10°C
    "cool": "#58d68d",        # Green for 10-20°C
    "warm": "#f39c12",        # Orange for 20-30°C
    "hot": "#e67e22",         # Dark orange for 30-35°C
    "very_hot": "#e74c3c"     # Red for > 35°C
}