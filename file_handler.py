# Import json, Bridge Class from bridge.py and Inspection class from inspection.py
import json

from bridge import Bridge
from inspection import Inspection


class FileHandler:
    """
    Handle the saving and loading of bridge data to and from a JSON file.
    """

    def __init__(self, data_file="registered_bridges.json"):
        """
        Initialize the FileHandler with a target filename.
        """
        self.data_file = data_file

    def load_data(self):
        """
        Load bridge data from the JSON file and reconstruct objects.
        """
        bridges_data = {}

        try:
            # Open the JSON file and read its contents
            with open(self.data_file, "r") as file:
                saved_data = json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            # Return empty dictionary if file is missing or invalid
            return bridges_data

        # Loop through each saved bridge and reconstruct objects
        for bridge_info in saved_data:
            # Create a Bridge object from saved data
            bridge = Bridge(
                bridge_info["bridge_id"],
                bridge_info["name"],
                bridge_info["location"],
                bridge_info["bridge_type"],
                bridge_info["year_built"]
            )

            # Reconstruct and attach inspection history
            for inspection_info in bridge_info.get("inspections", []):
                inspection = Inspection(
                    inspection_info["date"],
                    inspection_info["inspector_name"],
                    inspection_info["condition_score"],
                    inspection_info["defects_found"],
                    inspection_info["recommendations"]
                )
                bridge.add_inspection(inspection)

            # Store bridge using bridge ID as key
            bridges_data[bridge.bridge_id] = bridge

        return bridges_data

    def save_data(self, bridges_data):
        """
        Convert bridge objects into dictionaries and save them to a JSON file.
        """
        # Convert bridge objects to dictionaries
        data_to_save = [
            bridge.to_dictionary() for bridge in bridges_data.values()
        ]

        # Write the data to the JSON file 
        with open(self.data_file, "w") as file:
            json.dump(data_to_save, file, indent=4)