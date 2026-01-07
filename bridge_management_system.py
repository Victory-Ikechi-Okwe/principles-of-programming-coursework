from datetime import datetime

from bridge import Bridge
from inspection import Inspection
from file_handler import FileHandler


class BridgeManagementSystem:
    """
    Control the management of bridges and their associated inspections.
    """

    def __init__(self):
        """
        Initialize the system and load existing data from storage.
        """
        self.file_handler = FileHandler()

        # Load bridge data from file and store in a dictionary
        # This returns a dictionary of Bridge objects keyed by bridge_id
        self.bridge_database = self.file_handler.load_data()

    def add_bridge(self, bridge_id, name, location, bridge_type, year_built):
        """
        Add a new bridge to the system.
        """
        # Check if the bridge ID already exists
        if bridge_id in self.bridge_database:
            return False

        # Create a new Bridge object
        bridge = Bridge(bridge_id, name, location, bridge_type, year_built)

        # Store the bridge using its ID as the key
        self.bridge_database[bridge_id] = bridge
        return True

    def get_bridge(self, bridge_id):
        """
        Retrieve a bridge object using its unique ID.
        """
        return self.bridge_database.get(bridge_id)

    def search_bridge(self, keyword):
        """
        Search for bridges by matching a keyword against ID, name, location, 
        year built, or type. Returns a list of matching bridge objects.
        """
        # Convert search keyword to lowercase
        keyword = keyword.lower()

        # Create a list to store bridges that meet the search criteria
        filtered_bridges = []

        # Iterate through the bridge database values
        for bridge in self.bridge_database.values():
            # Collect attributes into a list and convert numbers to strings
            field_to_search = [
                str(bridge.bridge_id),
                bridge.name,
                bridge.location,
                str(bridge.year_built),
                bridge.bridge_type
            ]
            
            # Combine fields and check for a case-insensitive match
            if keyword in " ".join(field_to_search).lower():
                # Add to filtered list
                filtered_bridges.append(bridge)
                
        # Return the list of matching bridges
        return filtered_bridges

    def update_bridges(self, bridge_id, name=None, location=None, 
                       bridge_type=None, year_built=None, **kwargs):
        """
        Update information of an existing bridge.
        """
        bridge = self.get_bridge(bridge_id)

        # If bridge does not exist stop
        if bridge is None:
            return False

        # Only update if the user provided a value
        if name is not None and name != "":
            bridge.name = name

        if location is not None and location != "":
            bridge.location = location

        if bridge_type is not None and bridge_type != "":
            bridge.bridge_type = bridge_type

        if year_built is not None:
            bridge.year_built = year_built

        return True

    def record_inspection(self, bridge_id, date, inspector_name,
                          condition_score, defects_found, recommendations):
        """
        Create and record a new inspection for a specific bridge.
        """
        # Get the bridge from bridge_database
        bridge = self.get_bridge(bridge_id)

        # If bridge does not exist, stop
        if bridge is None:
            return False

        # Create a new Inspection object
        inspection = Inspection(
            date,
            inspector_name,
            condition_score,
            defects_found,
            recommendations
        )

        # Add an inspection to the bridge
        bridge.add_inspection(inspection)
        return True

    def get_inspections(self, bridge_id):
        """
        Retrieve the full inspection history for a specific bridge.
        """
        bridge = self.get_bridge(bridge_id)
        if bridge is None:
            return []

        return bridge.inspections

    def urgent_bridges(self, threshold=40):
        """
        Identify bridges with a condition score below a threshold.
        """
        urgent_maintenance = []

        for bridge in self.bridge_database.values():
            last_inspection = bridge.get_latest_inspection()

            if last_inspection is None:
                score = 0
            else:
                score = last_inspection.condition_score

            if score < threshold:
                urgent_maintenance.append(bridge)

        return urgent_maintenance

    def summary_report(self):
        """
        Generate a statistical summary of all bridges in the system.
        """
        summary = {
            "total_bridges": 0,
            "Excellent": 0,
            "Good": 0,
            "Fair": 0,
            "Poor": 0,
            "average_score": 0,
            "not_inspected_last_2_years": []
        }

        total_score = 0
        score_count = 0

        # Use the current year instead of a hardcoded year
        current_year = datetime.now().year

        for bridge in self.bridge_database.values():
            summary["total_bridges"] += 1

            category = bridge.bridge_condition()
            summary[category] += 1

            last_inspection = bridge.get_latest_inspection()

            if last_inspection is not None:
                total_score += last_inspection.condition_score
                score_count += 1

                # Parse year from date string (expects YYYY-MM-DD format)
                inspected_year = int(last_inspection.date[:4])
                if current_year - inspected_year >= 2:
                    summary["not_inspected_last_2_years"].append(bridge)
            else:
                summary["not_inspected_last_2_years"].append(bridge)

        if score_count > 0:
            summary["average_score"] = round(total_score / score_count, 2)

        return summary

    def save_bridges(self):
        """
        Persist current state of all bridge data to the JSON file.
        """
        self.file_handler.save_data(self.bridge_database)

        # Reload database after saving to keep search consistent
        self.bridge_database = self.file_handler.load_data()