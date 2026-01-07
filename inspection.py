class Inspection:
    """
    Represent a single bridge inspection and its findings.
    """

    def __init__(self, date, inspector_name, condition_score, 
                 defects_found, recommendations):
        """
        Initialize a new Inspection instance with provided details.
        """
        self.date = date
        self.inspector_name = inspector_name
        self.condition_score = condition_score
        self.defects_found = defects_found
        self.recommendations = recommendations

    def to_dictionary(self):
        """
        Convert the inspection data into a dictionary format for effective 
        JSON storage.
        """
        # Return structured data for JSON storage
        return {
            "date": self.date,
            "inspector_name": self.inspector_name,
            "condition_score": self.condition_score,
            "defects_found": self.defects_found,
            "recommendations": self.recommendations
        }