import json
import turtle
import urllib.request
import logging
import sys
from math import radians, cos, sin, asin, sqrt
from geopy.geocoders import Nominatim
import time as time_module

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('iss_tracker.log'),
        logging.StreamHandler()
    ]
)

def setup():
    """Initialize the turtle graphics screen and ISS object."""
    try:
        turtle.title('ISS Tracker')

        # Setup the world map
        screen = turtle.Screen()
        screen.setup(1189, 848)
        screen.setworldcoordinates(-180, -90, 180, 90)
        screen.bgpic("map.gif") 

        # Setup ISS object
        screen.register_shape("iss.gif")
        iss = turtle.Turtle()
        iss.shape("iss.gif")
        iss.penup()
        
        logging.info("Screen setup completed successfully")
        return iss
    except Exception as e:
        logging.error(f"Error setting up screen: {e}")
        sys.exit(1)

def astronaut_details():
    """Fetch and display current astronauts on the ISS."""
    try:
        response = urllib.request.urlopen("http://api.open-notify.org/astros.json", timeout=5)
        result = json.loads(response.read())

        # Extract and print the astronaut's details
        num_astronauts = result['number']
        print(f"\n{'='*50}")
        print(f"There are currently {num_astronauts} astronauts on the ISS:")
        for person in result["people"]:
            print(f"  • {person['name']} ({person['craft']})")
        print(f"{'='*50}\n")
        logging.info(f"Successfully fetched {num_astronauts} astronauts on ISS")
    except urllib.error.URLError as e:
        logging.error(f"URL Error fetching astronaut details: {e}")
    except json.JSONDecodeError as e:
        logging.error(f"Error parsing astronaut JSON: {e}")
    except Exception as e:
        logging.error(f"Unexpected error fetching astronaut details: {e}")

def get_coordinates():
    """Fetch current ISS coordinates from API."""
    try:
        response = urllib.request.urlopen("http://api.open-notify.org/iss-now.json", timeout=5)
        result = json.loads(response.read())   

        # Extract the ISS location and time
        location = result["iss_position"]
        lat = float(location['latitude'])
        lon = float(location['longitude'])
        timestamp = result["timestamp"]
        
        logging.debug(f"ISS coordinates fetched: lat={lat}, lon={lon}")
        return lon, lat, timestamp
    except urllib.error.URLError as e:
        logging.error(f"URL Error fetching ISS coordinates: {e}")
        raise
    except (json.JSONDecodeError, KeyError, ValueError) as e:
        logging.error(f"Error parsing ISS coordinates: {e}")
        raise

def haversine(lon1, lat1, lon2, lat2):
    """
    Calculate the great circle distance in kilometers between two points 
    on the earth (specified in decimal degrees).
    
    Args:
        lon1, lat1: Starting longitude and latitude
        lon2, lat2: Ending longitude and latitude
        
    Returns:
        Distance in kilometers
    """
    # Convert decimal degrees to radians 
    lon1, lat1, lon2, lat2 = map(radians, [lon1, lat1, lon2, lat2])

    # Haversine formula 
    dlon = lon2 - lon1 
    dlat = lat2 - lat1 
    a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
    c = 2 * asin(sqrt(a)) 
    r = 6371  # Radius of earth in kilometers
    return c * r

def calc_speed(lon1, lat1, time1, lon2, lat2, time2):
    """
    Calculate speed of ISS between two measurements.
    
    Args:
        lon1, lat1, time1: First position and timestamp
        lon2, lat2, time2: Second position and timestamp
        
    Returns:
        Speed in kilometers per hour, rounded to 2 decimal places
    """
    d = haversine(lon1, lat1, lon2, lat2)
    t = time2 - time1 or 1  # Handle zero time difference
    return round((d / t) * 3600, 2)

def get_location(lon, lat, location_cache={}):
    """
    Get country/location name from coordinates using Nominatim API.
    
    Args:
        lon, lat: Longitude and latitude
        location_cache: Cache for frequent locations
        
    Returns:
        Country name or 'Ocean' if over water
    """
    cache_key = (round(lat, 1), round(lon, 1))
    if cache_key in location_cache:
        return location_cache[cache_key]
    
    try:
        geolocator = Nominatim(user_agent="iss-tracker-app")
        location = geolocator.reverse(f'{lat}, {lon}', language='pt')
        
        if location is None:
            result = 'Ocean'
        else:
            result = location.raw.get('address', {}).get('country', 'Unknown')
        
        location_cache[cache_key] = result
        return result
    except Exception as e:
        logging.warning(f"Error getting location for ({lat}, {lon}): {e}")
        return 'Unknown'

def main(trail=False):
    """
    Main tracking loop for ISS position updates.
    
    Args:
        trail: Boolean to show ISS trail on map
    """
    try:
        logging.info("Starting ISS Tracker...")
        iss = setup()
        astronaut_details()

        prev_lon, prev_lat, prev_time = get_coordinates()  # Initialize reference values
        logging.info("Initial coordinates fetched")

        while True:
            try:
                lon, lat, current_time = get_coordinates()
                speed = calc_speed(prev_lon, prev_lat, prev_time, lon, lat, current_time)
                location = get_location(lon, lat)

                # Update the ISS location on the map
                iss.goto(lon, lat)

                if trail:
                    iss.dot(size=2)  # Plot trail dots

                # Output speed and country to terminal
                print(f'Speed: {speed} km/hr | Above: {location}')
                logging.info(f'Position: ({lat:.2f}, {lon:.2f}) | Speed: {speed} km/hr | Location: {location}')

                prev_lon, prev_lat, prev_time = lon, lat, current_time  # Update reference values
                time_module.sleep(5)  # Refresh each 5 seconds
                
            except KeyboardInterrupt:
                logging.info("Tracking paused by user (press Ctrl+C again to exit)")
                time_module.sleep(1)
            except Exception as e:
                logging.error(f"Error in tracking loop: {e}")
                time_module.sleep(5)  # Wait before retry
                
    except KeyboardInterrupt:
        logging.info("ISS Tracker terminated by user")
        print("\n✓ Tracker stopped gracefully")
        sys.exit(0)
    except Exception as e:
        logging.critical(f"Critical error in main: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main(trail=False)