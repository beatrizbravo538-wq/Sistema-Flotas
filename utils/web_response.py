from PyQt6.QtCore import QObject, pyqtSlot
from datetime import datetime

class PythonObject(QObject):
    def __init__(self, window):
        super().__init__()
        self.window = window

    @pyqtSlot(float, float, str)
    def sendLatLng(self, lat, lng, pointType):
        # Update the labels with latitude and longitude
        self.window.update_labels(lat, lng, pointType)

    @pyqtSlot(float, float, str, str, str, str, str, str, str)
    def updateLabelsWithAddress(self, lat, lng, road, suburb, city, state, postcode, country, pointType):
        """Update QLineEdit widgets with address components and coordinates."""
        if pointType == 'start':
            self.window.start_road_edit.setText(road)
            self.window.start_suburb_edit.setText(suburb)
            self.window.start_city_edit.setText(city)
            self.window.start_state_edit.setText(state)
            self.window.start_postcode_edit.setText(postcode)
            self.window.start_country_edit.setText(country)
        elif pointType == 'end':
            self.window.dest_road_edit.setText(road)
            self.window.dest_suburb_edit.setText(suburb)
            self.window.dest_city_edit.setText(city)
            self.window.dest_state_edit.setText(state)
            self.window.dest_postcode_edit.setText(postcode)
            self.window.dest_country_edit.setText(country)

    @pyqtSlot(float, float)
    def updateRouteDetails(self, distance, duration):
        # Convert distance from meters to kilometers
        km_distance = distance / 1000
        self.window.route_km_value.setText(f"{km_distance:.2f} km")

        # Convert duration from seconds to minutes
        minutes = duration / 60
        self.window.estimated_time_value.setText(f"{minutes:.2f} min")

        # Generate a route ID (for simplicity, using the current timestamp)
        route_id = datetime.now().strftime("%Y%m%d%H%M%S")
        self.window.route_id_value.setText(route_id)

        # Set the current date (m/d/y format)
        current_date = datetime.now().strftime("%m/%d/%Y")
        self.window.estimated_date_value.setText(current_date)