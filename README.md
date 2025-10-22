# Python Weather App (API) Project

A modern, user-friendly weather application built with Python's Tkinter GUI framework and the OpenWeatherMap API. This application provides real-time weather information with an intuitive interface and dynamic visual elements.

## Features

- **Real-time Weather Data**: Get current weather information for any city worldwide
- **Beautiful GUI**: Modern dark theme with intuitive design
- **Dynamic Elements**: Weather icons and temperature-based color coding
- **Comprehensive Information**: Temperature, humidity, pressure, wind speed, and more
- **Error Handling**: Robust error handling for network issues and invalid inputs
- **Auto-refresh**: Real-time clock display and weather refresh functionality

## Screenshots

The application features:
- Clean, modern dark theme interface
- Weather icons that change based on conditions
- Temperature display with color coding (blue for cold, red for hot)
- Detailed weather information including feels-like temperature, humidity, pressure, and wind speed

## Prerequisites

- Python 3.6 or higher
- Internet connection for API requests
- OpenWeatherMap API key (free)

## Installation

1. **Clone or download the project files**
   ```
   weather_app.py
   config.py
   requirements.txt
   README.md
   ```

2. **Install required packages**
   ```bash
   pip install -r requirements.txt
   ```

3. **Get your OpenWeatherMap API key**
   - Visit [OpenWeatherMap API](https://openweathermap.org/api)
   - Sign up for a free account
   - Navigate to API keys section
   - Copy your API key

4. **Configure the application**
   - Open `config.py`
   - Replace `"your_api_key_here"` with your actual API key:
     ```python
     OPENWEATHERMAP_API_KEY = "your_actual_api_key_here"
     ```

## Usage

1. **Run the application**
   ```bash
   python weather_app.py
   ```

2. **Using the app**
   - Enter a city name in the input field
   - Click "Get Weather" or press Enter
   - View the weather information displayed
   - Use "Refresh" to update current city's weather
   - Use "Clear" to reset the display

## Configuration Options

You can customize the application by modifying `config.py`:

- **Temperature Units**: Change between Celsius, Fahrenheit, or Kelvin
- **Default City**: Set a default city to load on startup
- **UI Colors**: Customize the color scheme
- **Weather Icons**: Modify weather condition icons
- **Window Size**: Adjust application dimensions

## Project Structure

```
weather-app/
│
├── weather_app.py      # Main application file
├── config.py           # Configuration settings
├── requirements.txt    # Python dependencies
└── README.md          # Project documentation
```

## Technical Details

### Architecture
- **GUI Framework**: Tkinter (built-in with Python)
- **API Integration**: OpenWeatherMap REST API
- **HTTP Requests**: Requests library
- **Threading**: Prevents GUI freezing during API calls
- **Error Handling**: Comprehensive exception handling

### Key Components
- `WeatherApp` class: Main application logic
- Configuration management: Centralized settings
- Input validation: Ensures valid city names
- Dynamic UI updates: Real-time weather display
- Temperature color coding: Visual temperature representation

### API Integration
- Uses OpenWeatherMap Current Weather Data API
- Supports metric, imperial, and Kelvin units
- Handles various HTTP status codes
- Implements timeout and connection error handling

## Error Handling

The application handles various error scenarios:
- Invalid API keys
- Network connectivity issues
- City not found errors
- Request timeouts
- Invalid user input
- API rate limiting

## Security Considerations

- API keys are stored in a separate configuration file
- No sensitive data is logged or exposed
- Input validation prevents injection attacks
- Secure HTTPS API requests

## Testing

### Manual Testing Checklist
- [ ] Application starts without errors
- [ ] City search works with valid cities
- [ ] Error messages display for invalid cities
- [ ] Network error handling works
- [ ] Refresh functionality works
- [ ] Clear functionality works
- [ ] Real-time clock updates
- [ ] Weather icons display correctly
- [ ] Temperature colors change appropriately

### Test Cases
1. **Valid City**: Enter "London" - should display weather data
2. **Invalid City**: Enter "XYZ123" - should show error message
3. **Empty Input**: Leave field empty - should show validation error
4. **Network Error**: Disconnect internet - should show connection error
5. **Invalid API Key**: Use wrong key - should show API error

## Deployment Options

### Local Deployment
- Run directly with Python interpreter
- Create desktop shortcuts for easy access

### Executable Creation
Use PyInstaller to create standalone executables:
```bash
pip install pyinstaller
pyinstaller --onefile --windowed weather_app.py
```

### Distribution
- Package with all dependencies
- Include setup instructions
- Provide sample configuration file

## Troubleshooting

### Common Issues

1. **"Please set your OpenWeatherMap API key"**
   - Solution: Add your API key to `config.py`

2. **"No internet connection"**
   - Solution: Check your network connection

3. **"City not found"**
   - Solution: Check city name spelling, try different format

4. **Application won't start**
   - Solution: Ensure Python 3.6+ and required packages are installed

### Getting Help
- Check the error messages displayed in the application
- Verify your API key is valid and active
- Ensure all required packages are installed
- Check your internet connection

## Future Enhancements

Potential improvements for future versions:
- 5-day weather forecast
- Weather maps integration
- Location-based weather (GPS)
- Weather alerts and notifications
- Historical weather data
- Multiple city comparison
- Weather widgets for desktop

## Contributing

This project was created as part of a learning exercise. Feel free to:
- Report bugs or issues
- Suggest new features
- Improve the code structure
- Enhance the user interface
- Add new functionality

## License

This project is created for educational purposes. Feel free to use and modify as needed.

## Additional Resources

- [Python Tkinter Documentation](https://docs.python.org/3/library/tkinter.html)
- [OpenWeatherMap API Documentation](https://openweathermap.org/api)
- [Requests Library Documentation](https://docs.python-requests.org/)
- [JSON Processing in Python](https://docs.python.org/3/library/json.html)
- [Error Handling Best Practices](https://docs.python.org/3/tutorial/errors.html)

---

**Note**: This application requires an active internet connection and a valid OpenWeatherMap API key to function properly.