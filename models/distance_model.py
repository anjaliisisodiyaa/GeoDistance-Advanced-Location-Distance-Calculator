import math
from geopy.geocoders import Nominatim
from geopy.exc import GeocoderTimedOut, GeocoderServiceError

class GeoDistanceCalculator:
    """A robust model to calculate distance between two locations."""

    def __init__(self, user_agent="geoapi"):
        self.geolocator = Nominatim(user_agent=user_agent, timeout=10)

    def get_coordinates(self, place):
        """Get latitude and longitude for a place."""
        try:
            location = self.geolocator.geocode(place)
            if location:
                return location.latitude, location.longitude
            else:
                raise ValueError(f"Could not find coordinates for '{place}'.")
        except (GeocoderTimedOut, GeocoderServiceError) as e:
            raise ConnectionError(f"Geolocation service error: {e}")

    @staticmethod
    def calculate_distance(lat1, lon1, lat2, lon2):
        """Calculate distance using Haversine formula."""
        lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])
        dlat = lat2 - lat1
        dlon = lon2 - lon1
        a = math.sin(dlat / 2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2)**2
        c = 2 * math.asin(math.sqrt(a))
        R = 6371.0  # Earth radius in km
        return R * c

    def distance_between_places(self, place1, place2):
        """Return distance in km between two places."""
        lat1, lon1 = self.get_coordinates(place1)
        lat2, lon2 = self.get_coordinates(place2)
        return self.calculate_distance(lat1, lon1, lat2, lon2)
