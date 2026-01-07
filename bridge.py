# Import Inspection Class from inspection.py
from inspection import Inspection


class Bridge:
    """
    Represents a bridge and its associated inspection history.
    """

    def __init__(self, bridge_id, name, location, bridge_type, year_built):
        """
        Initialize a new Bridge instance.
        """
        self.bridge_id = bridge_id
        self.name = name
        self.location = location
        self.bridge_type = bridge_type
        self.year_built = year_built

        # Create an empty list to store Inspection objects
        self.inspections = []

    def add_inspection(self, inspection):
        """
        Add a new inspection record to the bridge.
        """
        # Check that the input is an Inspection object before adding it
        if isinstance(inspection, Inspection):
            self.inspections.append(inspection)

    def get_latest_inspection(self):
        """
        Retrieve the most recent inspection based on date.
        """
        if not self.inspections:
            return None

        latest_inspection = self.inspections[0]

        # Loop through inspections to find the most recent based on date
        for ins in self.inspections:
            if ins.date > latest_inspection.date:
                latest_inspection = ins

        return latest_inspection

    def inspection_count(self):
        """
        Return the total number of inspections recorded for this bridge.
        """
        return len(self.inspections)

    def bridge_condition(self):
        """
        Determine the bridge's condition rating based on the latest inspection.
        """
        last_inspection = self.get_latest_inspection()

        if last_inspection is None:
            score = 0
        else:
            score = last_inspection.condition_score

        # Determine bridge condition based on score
        if score >= 80:
            return "Excellent"
        elif score >= 60:
            return "Good"
        elif score >= 40:
            return "Fair"
        else:
            return "Poor"

    def to_dictionary(self):
        """
        Convert the bridge data and history into a dictionary format.
        """
        # Initialize a list to hold inspection data
        inspections_as_dicts = []

        for ins in self.inspections:
            # Convert each Inspection object to a dictionary and store it
            inspections_as_dicts.append(ins.to_dictionary())

        # Return a JSON structured dictionary
        return {
            "bridge_id": self.bridge_id,
            "name": self.name,
            "location": self.location,
            "bridge_type": self.bridge_type,
            "year_built": self.year_built,
            "inspections": inspections_as_dicts
        }

    def __str__(self):
        """
        Return a string summary of the bridge and its score.
        """
        last_inspection = self.get_latest_inspection()

        # Check if an inspection exists to avoid displaying empty data
        if last_inspection is not None:
            latest_score = last_inspection.condition_score
        else:
            latest_score = "Not Available"

        # Format bridge details and store into a readable summary string
        return (
            f"{self.bridge_id} | {self.name} | {self.location} | "
            f"{self.bridge_type} | Year Built: {self.year_built} | "
            f"Latest Condition Score: {latest_score}"
        )