import tkinter as tk
from tkinter import ttk, messagebox
import requests
import json
from datetime import datetime
import threading
from config import *

class WeatherApp:
    def __init__(self, root):
        self.root = root
        self.api_key = OPENWEATHERMAP_API_KEY
        self.base_url = OPENWEATHERMAP_BASE_URL
        
        self.setup_window()
        self.create_widgets()
        self.setup_autocomplete()
        self.update_time()
        
    def setup_window(self):
        """Configure the main window"""
        self.root.title("Weather App")
        self.root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self.root.configure(bg=BACKGROUND_COLOR)
        self.root.resizable(False, False)
        
        # Center the window on screen
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() // 2) - (WINDOW_WIDTH // 2)
        y = (self.root.winfo_screenheight() // 2) - (WINDOW_HEIGHT // 2)
        self.root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}+{x}+{y}")
        
    def create_widgets(self):
        """Create and arrange all GUI widgets"""
        # Main frame
        main_frame = tk.Frame(self.root, bg='#2c3e50')
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Title Label
        title_label = tk.Label(
            main_frame,
            text="🌤️ Weather App",
            font=('Arial', 24, 'bold'),
            fg='#ecf0f1',
            bg='#2c3e50'
        )
        title_label.pack(pady=(0, 30))
        
        # Date and Time Display
        self.datetime_label = tk.Label(
            main_frame,
            text="",
            font=('Arial', 12),
            fg='#bdc3c7',
            bg='#2c3e50'
        )
        self.datetime_label.pack(pady=(0, 20))
        
        # Input Section Frame
        input_frame = tk.Frame(main_frame, bg='#2c3e50')
        input_frame.pack(pady=(0, 30))
        
        # City Input Label
        input_label = tk.Label(
            input_frame,
            text="Enter City Name:",
            font=('Arial', 14, 'bold'),
            fg='#ecf0f1',
            bg='#2c3e50'
        )
        input_label.pack(pady=(0, 10))
        
        # City Input Combobox with Dropdown
        self.city_entry = ttk.Combobox(
            input_frame,
            font=('Arial', 14),
            width=23,
            justify='center',
            values=POPULAR_CITIES,
            state='normal'
        )
        self.city_entry.pack(pady=(0, 15))
        self.city_entry.bind('<Return>', lambda event: self.get_weather())
        self.city_entry.set(DEFAULT_CITY)  # Set default city
        
        # Get Weather Button
        self.weather_button = tk.Button(
            input_frame,
            text="🔍 Get Weather",
            font=('Arial', 14, 'bold'),
            bg='#3498db',
            fg='white',
            relief='flat',
            padx=20,
            pady=10,
            cursor='hand2',
            command=self.get_weather
        )
        self.weather_button.pack()
        
        # Results Display Frame
        self.results_frame = tk.Frame(main_frame, bg='#34495e', relief='raised', bd=2)
        self.results_frame.pack(fill='x', pady=(30, 0))
        
        # Weather Information Labels
        self.city_label = tk.Label(
            self.results_frame,
            text="",
            font=('Arial', 18, 'bold'),
            fg='#ecf0f1',
            bg='#34495e'
        )
        self.city_label.pack(pady=(20, 10))
        
        self.weather_icon_label = tk.Label(
            self.results_frame,
            text="",
            font=('Arial', 48),
            bg='#34495e'
        )
        self.weather_icon_label.pack(pady=(0, 10))
        
        self.temperature_label = tk.Label(
            self.results_frame,
            text="",
            font=('Arial', 36, 'bold'),
            fg='#e74c3c',
            bg='#34495e'
        )
        self.temperature_label.pack(pady=(0, 10))
        
        self.description_label = tk.Label(
            self.results_frame,
            text="",
            font=('Arial', 16),
            fg='#ecf0f1',
            bg='#34495e'
        )
        self.description_label.pack(pady=(0, 15))
        
        # Feels Like Temperature Label
        self.feels_like_label = tk.Label(
            self.results_frame,
            text="",
            font=('Arial', 14),
            fg='#95a5a6',
            bg='#34495e'
        )
        self.feels_like_label.pack(pady=(0, 10))
        
        # Additional Weather Info Frame
        info_frame = tk.Frame(self.results_frame, bg='#34495e')
        info_frame.pack(pady=(0, 20))
        
        self.humidity_label = tk.Label(
            info_frame,
            text="",
            font=('Arial', 12),
            fg='#bdc3c7',
            bg='#34495e'
        )
        self.humidity_label.pack(side='left', padx=20)
        
        self.pressure_label = tk.Label(
            info_frame,
            text="",
            font=('Arial', 12),
            fg='#bdc3c7',
            bg='#34495e'
        )
        self.pressure_label.pack(side='left', padx=20)
        
        self.wind_label = tk.Label(
            info_frame,
            text="",
            font=('Arial', 12),
            fg='#bdc3c7',
            bg='#34495e'
        )
        self.wind_label.pack(side='left', padx=20)
        
        # Control Buttons Frame
        control_frame = tk.Frame(main_frame, bg='#2c3e50')
        control_frame.pack(pady=(20, 0))
        
        # Clear Button
        clear_button = tk.Button(
            control_frame,
            text="🗑️ Clear",
            font=('Arial', 12),
            bg='#e74c3c',
            fg='white',
            relief='flat',
            padx=15,
            pady=5,
            cursor='hand2',
            command=self.clear_display
        )
        clear_button.pack(side='left', padx=(0, 10))
        
        # Refresh Button
        refresh_button = tk.Button(
            control_frame,
            text="🔄 Refresh",
            font=('Arial', 12),
            bg='#27ae60',
            fg='white',
            relief='flat',
            padx=15,
            pady=5,
            cursor='hand2',
            command=self.refresh_weather
        )
        refresh_button.pack(side='left')
        
        # Initially hide results frame
        self.results_frame.pack_forget()
        
    def setup_autocomplete(self):
        """Setup autocomplete functionality for city combobox"""
        def filter_cities(event=None):
            typed = self.city_entry.get().lower()  # Convert to lowercase for case-insensitive matching
            if typed == '':
                # Show all cities when empty
                self.city_entry['values'] = POPULAR_CITIES
            else:
                # Filter cities that contain the typed text (case-insensitive)
                filtered = [city for city in POPULAR_CITIES if typed in city.lower()]
                self.city_entry['values'] = filtered
                
            # Show dropdown after filtering
            if len(self.city_entry['values']) > 0:
                self.city_entry.event_generate('<Down>')
                
        def on_click(event=None):
            # Show all cities when clicking the dropdown arrow
            self.city_entry['values'] = POPULAR_CITIES
            
        # Bind events - simplified to avoid conflicts
        self.city_entry.bind('<KeyRelease>', filter_cities)
        self.city_entry.bind('<Button-1>', on_click)
        
    def update_time(self):
        """Update the date and time display"""
        current_time = datetime.now().strftime("%A, %B %d, %Y - %I:%M:%S %p")
        self.datetime_label.config(text=current_time)
        self.root.after(1000, self.update_time)  # Update every second
        
    def get_weather_icon(self, weather_main):
        """Get appropriate weather icon based on weather condition"""
        weather_main = weather_main.lower()
        return WEATHER_ICONS.get(weather_main, "🌤️")  # Default icon
        
    def get_temperature_color_name(self, temp):
        """Get color name based on temperature"""
        if temp < 0:
            return "Blue (Very Cold)"
        elif temp < 10:
            return "Light Blue (Cold)"
        elif temp < 20:
            return "Green (Cool)"
        elif temp < 30:
            return "Orange (Warm)"
        elif temp < 35:
            return "Dark Orange (Hot)"
        else:
            return "Red (Very Hot)"
            
    def get_temperature_color(self, temp):
        """Get color based on temperature"""
        if temp < 0:
            return TEMP_COLORS["very_cold"]
        elif temp < 10:
            return TEMP_COLORS["cold"]
        elif temp < 20:
            return TEMP_COLORS["cool"]
        elif temp < 30:
            return TEMP_COLORS["warm"]
        elif temp < 35:
            return TEMP_COLORS["hot"]
        else:
            return TEMP_COLORS["very_hot"]
            
    def validate_input(self, city):
        """Validate city input"""
        if not city or city.strip() == "":
            messagebox.showerror("Error", "Please enter a city name!")
            return False
        if len(city.strip()) < 2:
            messagebox.showerror("Error", "City name must be at least 2 characters long!")
            return False
        return True
        
    def get_weather(self):
        """Fetch weather data from API"""
        city = self.city_entry.get().strip()
        
        if not self.validate_input(city):
            return
            
        if self.api_key == "your_api_key_here":
            messagebox.showerror("API Key Error", 
                               "Please set your OpenWeatherMap API key in config.py!")
            return
            
        # Show loading state
        self.weather_button.config(text="Loading...", state="disabled")
        self.root.update()
        
        # Use threading to prevent GUI freezing
        thread = threading.Thread(target=self._fetch_weather_data, args=(city,))
        thread.daemon = True
        thread.start()
        
    def _fetch_weather_data(self, city):
        """Fetch weather data from API in a separate thread"""
        debug_info = []
        try:
            # Format city name (strip whitespace and capitalize properly)
            city = city.strip().title()
            debug_info.append(f"🔍 Fetching weather for: {city}")
            print(f"DEBUG: Fetching weather for: {city}")  # Debug
            
            # API request parameters
            params = {
                'q': city,
                'appid': self.api_key,
                'units': TEMPERATURE_UNIT
            }
            
            # Make API request
            response = requests.get(self.base_url, params=params, timeout=10)
            debug_info.append(f"📡 API Response Status: {response.status_code}")
            print(f"DEBUG: API Response Status: {response.status_code}")  # Debug
            
            if response.status_code == 200:
                weather_data = response.json()
                debug_info.append(f"✅ Weather data received for: {weather_data.get('name', 'Unknown')}")
                print(f"DEBUG: Weather data received: {weather_data.get('name', 'Unknown')}")  # Debug
                # Update GUI in main thread with debug info
                self.root.after(0, lambda: self.display_weather(weather_data, debug_info))
            elif response.status_code == 404:
                self.root.after(0, lambda: messagebox.showerror("Error", "City not found!"))
            elif response.status_code == 401:
                self.root.after(0, lambda: messagebox.showerror("Error", "Invalid API key!"))
            else:
                self.root.after(0, lambda: messagebox.showerror("Error", f"Error: {response.status_code}"))
                
        except requests.exceptions.Timeout:
            self.root.after(0, lambda: messagebox.showerror("Error", "Request timeout! Please try again."))
        except requests.exceptions.ConnectionError:
            self.root.after(0, lambda: messagebox.showerror("Error", "No internet connection!"))
        except Exception as e:
            error_msg = str(e)
            if "API key" in error_msg.lower() or "401" in error_msg:
                self.root.after(0, lambda: messagebox.showwarning("API Key Issue", 
                    "Your API key is not yet activated. Please wait a couple of hours for activation.\n\n"
                    "According to OpenWeatherMap, new API keys take time to activate."))
            else:
                self.root.after(0, lambda: messagebox.showerror("Error", f"An error occurred: {error_msg}"))
            print(f"API Error: {error_msg}")  # Debug message
        finally:
            # Reset button state
            self.root.after(0, lambda: self.weather_button.config(text="🔍 Get Weather", state="normal"))
            
    def display_weather(self, weather_data, debug_info=None):
        """Display weather information"""
        if debug_info is None:
            debug_info = []
            
        debug_info.append(f"🎯 Display function called for: {weather_data.get('name', 'Unknown')}")
        print(f"DEBUG: display_weather called with data for: {weather_data.get('name', 'Unknown')}")  # Debug
        
        try:
            # Extract data
            city_name = weather_data['name']
            country = weather_data['sys']['country']
            temp = round(weather_data['main']['temp'])
            feels_like = round(weather_data['main']['feels_like'])
            humidity = weather_data['main']['humidity']
            pressure = weather_data['main']['pressure']
            description = weather_data['weather'][0]['description'].title()
            weather_main = weather_data['weather'][0]['main']
            wind_speed = weather_data['wind']['speed']
            
            # Get weather icon and temperature color
            icon = self.get_weather_icon(weather_main)
            temp_color = self.get_temperature_color(temp)
            
            # Get color name for debug display
            color_name = self.get_temperature_color_name(temp)
            
            debug_info.append(f"📊 Extracted data - City: {city_name}, Temp: {temp}°C, Description: {description}")
            debug_info.append(f"🎨 Weather Icon: {icon} | Temp Color: {color_name}")
            print(f"DEBUG: Extracted data - City: {city_name}, Temp: {temp}, Description: {description}")  # Debug
            
            # Update display
            self.weather_icon_label.config(text=icon)
            
            # Temperature unit symbol
            unit_symbol = "°C" if TEMPERATURE_UNIT == "metric" else "°F" if TEMPERATURE_UNIT == "imperial" else "K"
            
            self.temperature_label.config(text=f"{temp}{unit_symbol}", fg=temp_color)
            self.city_label.config(text=f"{city_name}, {country}")
            self.description_label.config(text=description)
            self.feels_like_label.config(text=f"Feels like: {feels_like}{unit_symbol}")
            self.humidity_label.config(text=f"Humidity: {humidity}%")
            self.pressure_label.config(text=f"Pressure: {pressure} hPa")
            
            # Wind speed unit
            wind_unit = "m/s" if TEMPERATURE_UNIT == "metric" else "mph"
            self.wind_label.config(text=f"Wind Speed: {wind_speed} {wind_unit}")
            
            # Store current city for refresh
            self.current_city = city_name
            
            debug_info.append("✅ Weather display updated successfully!")
            print("DEBUG: Weather display updated successfully")  # Debug
            
            # Show styled debug message box matching main app design
            if debug_info:
                self.show_styled_debug_info(debug_info, weather_data)
            
        except KeyError as e:
            messagebox.showerror("Error", f"Error parsing weather data: {str(e)}")
        except Exception as e:
            messagebox.showerror("Error", f"Error displaying weather: {str(e)}")
            
    def show_styled_debug_info(self, debug_info, weather_data):
        """Show debug information in a styled window matching the main app design"""
        # Create custom styled window
        debug_window = tk.Toplevel(self.root)
        debug_window.title("🔧 Weather App Debug Information")
        debug_window.geometry("500x400")
        debug_window.configure(bg=BACKGROUND_COLOR)
        debug_window.resizable(False, False)
        
        # Center the debug window
        debug_window.update_idletasks()
        x = (debug_window.winfo_screenwidth() // 2) - (250)
        y = (debug_window.winfo_screenheight() // 2) - (200)
        debug_window.geometry(f"500x400+{x}+{y}")
        
        # Main frame with app styling
        main_frame = tk.Frame(debug_window, bg=BACKGROUND_COLOR)
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Title with app styling
        title_label = tk.Label(
            main_frame,
            text="🔧 Weather App Debug Information",
            font=('Arial', 18, 'bold'),
            fg=TEXT_COLOR,
            bg=BACKGROUND_COLOR
        )
        title_label.pack(pady=(0, 20))
        
        # Separator
        separator = tk.Frame(main_frame, height=2, bg='#34495e')
        separator.pack(fill='x', pady=(0, 15))
        
        # Debug info section
        debug_frame = tk.Frame(main_frame, bg=BACKGROUND_COLOR)
        debug_frame.pack(fill='both', expand=True)
        
        # Debug information
        for info in debug_info:
            info_label = tk.Label(
                debug_frame,
                text=info,
                font=('Arial', 11),
                fg='#bdc3c7',
                bg=BACKGROUND_COLOR,
                anchor='w',
                justify='left'
            )
            info_label.pack(fill='x', pady=2)
        

        
        # Timestamp
        timestamp_label = tk.Label(
            main_frame,
            text=f"🕒 Timestamp: {datetime.now().strftime('%H:%M:%S')}",
            font=('Arial', 10, 'italic'),
            fg='#95a5a6',
            bg=BACKGROUND_COLOR
        )
        timestamp_label.pack(pady=(20, 10))
        
        # Close button with app styling
        close_button = tk.Button(
            main_frame,
            text="✖ Close",
            font=('Arial', 12, 'bold'),
            fg='white',
            bg=BUTTON_COLOR,
            activebackground=BUTTON_HOVER_COLOR,
            activeforeground='white',
            border=0,
            padx=20,
            pady=8,
            command=debug_window.destroy
        )
        close_button.pack(pady=(10, 0))
            
    def refresh_weather(self):
        """Refresh weather for current city"""
        if hasattr(self, 'current_city') and self.current_city:
            self.city_entry.delete(0, tk.END)
            self.city_entry.insert(0, self.current_city)
            self.get_weather()
        else:
            messagebox.showinfo("Info", "No city to refresh. Please search for a city first.")
            
    def clear_display(self):
        """Clear all weather information"""
        try:
            self.weather_icon_label.config(text="")
            self.temperature_label.config(text="")
            self.city_label.config(text="")
            self.description_label.config(text="")
            self.feels_like_label.config(text="")
            self.humidity_label.config(text="")
            self.pressure_label.config(text="")
            self.wind_label.config(text="")
            self.city_entry.set("")  # Use set() method for Combobox
            if hasattr(self, 'current_city'):
                delattr(self, 'current_city')
            print("Display cleared successfully")  # Debug message
        except Exception as e:
            print(f"Error clearing display: {e}")
            messagebox.showerror("Error", f"Error clearing display: {str(e)}")

def main():
    """Main function to run the weather app"""
    root = tk.Tk()
    app = WeatherApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()