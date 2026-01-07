from bridge_management_system import BridgeManagementSystem


def get_integer(message, minimum, maximum):
    """
    Prompt the user for a number and repeat until a valid integer is provided.
    """
    while True:
        user_input = input(message)

        # Check that the input is a number
        if not user_input.isdigit():
            print("Your input is invalid. Please enter a number.")
            continue

        value = int(user_input)

        # Check that the value is within the allowed range
        if value < minimum or value > maximum:
            print(f"Please enter a number between {minimum} and {maximum}.")
            continue

        return value


def show_menu():
    """
    Display the main menu options on the screen.
    """
    # Output the navigation menu to the console
    print("\n MENU SYSTEM")
    print("1. Add a new bridge")
    print("2. Record a new inspection")
    print("3. View all bridges")
    print("4. View inspection history for a bridge")
    print("5. Show urgent maintenance list")
    print("6. Show summary report")
    print("7. Search and filter bridge")
    print("8. Update bridge information")
    print("9. Save and exit")


def main():
    """
    Execute the bridge management program loop.
    """
    # Create the system object (this loads bridge data automatically)
    system = BridgeManagementSystem()

    # Repeat until the user chooses to save and exit
    while True:
        show_menu()

        # Check user choice
        choice = str(get_integer("Choose an option (1 - 9): ", 1, 9))

        # Add a new bridge
        if choice == "1":
            # Collect data for a new bridge entry
            bridge_id = input("Enter bridge ID: ")
            name = input("Enter bridge name: ")
            location = input("Enter location: ")
            bridge_type = input("Enter bridge type: ")
            year_built = get_integer("Enter year built: ", 0, 2025)

            # Attempt to add the bridge to the database
            added = system.add_bridge(
                bridge_id, name, location, bridge_type, year_built
            )

            # Provide feedback to the user on success or failure
            if added:
                print("Bridge added successfully.")
            else:
                print("Bridge ID already exists. Bridge not added.")

        # Record new inspection
        elif choice == "2":
            # Gather specific inspection details
            bridge_id = input("Enter bridge ID: ")
            date = input("Enter inspection date (YYYY-MM-DD): ")
            inspector_name = input("Enter inspector name: ")
            condition_score = get_integer(
                "Enter condition score (0–100): ", 0, 100
            )
            defects_found = input("Enter defects found: ")
            recommendations = input("Enter recommendations: ")

            # Send data to the system to be processed and saved
            recorded = system.record_inspection(
                bridge_id,
                date,
                inspector_name,
                condition_score,
                defects_found,
                recommendations
            )

            # Confirm if the bridge ID was valid and recorded
            if recorded:
                print("Inspection recorded successfully.")
            else:
                print("Bridge not found. Inspection not recorded.")

        # View all bridges
        elif choice == "3":
            # Check if there is data to display
            if system.bridge_database:
                print("\n ALL BRIDGES")
                # Use the Bridge class __str__ method to print each object
                for bridge in system.bridge_database.values():
                    print(bridge)
            else:
                print("No bridges available")

        # View inspection history for a bridge
        elif choice == "4":
            # Identify the specific bridge to query
            bridge_id = input("Enter bridge ID: ")
            bridge = system.get_bridge(bridge_id)

            # Check for existing inspections
            if bridge and bridge.inspections:
                print("\n INSPECTION HISTORY ")
                # Iterate through inspection records and format output
                for ins in bridge.inspections:
                    print(
                        f"Inspection Date: {ins.date} | "
                        f"Inspector: {ins.inspector_name} | "
                        f"Condition Score: {ins.condition_score}  | "
                        f"Defects Found: {ins.defects_found}  | "
                        f"Recommendations: {ins.recommendations}"
                    )
            else:
                print("No inspections found")

        # Show urgent maintenance list
        elif choice == "5":
            # Get threshold and filter bridges based on condition score
            threshold = get_integer("Enter urgent threshold score: ", 0, 100)
            urgent_list = system.urgent_bridges(threshold)

            # Display any bridges falling below the threshold
            if urgent_list:
                print("\n URGENT MAINTENANCE LIST ")
                for bridge in urgent_list:
                    last_ins = bridge.get_latest_inspection()
                    # Default to 0 if no inspection has ever occurred
                    score = 0 if last_ins is None else last_ins.condition_score
                    print(
                        f"Bridge ID: {bridge.bridge_id} | "
                        f"Name: {bridge.name} | Condition Score: {score}"
                    )
            else:
                print("No bridges need urgent maintenance")

        # Show summary report
        elif choice == "6":
            # Fetch pre-calculated statistics from the system
            report = system.summary_report()

            # Display high-level metrics
            print("\n SUMMARY REPORT ")
            print(f"Total number of bridges: {report['total_bridges']}")
            print(f"Average condition score: {report['average_score']}")
            
            # Display Bridge condition breakdown
            print("\n Bridge condition breakdown:")
            print(f"Excellent: {report['Excellent']}")
            print(f"Good:      {report['Good']}")
            print(f"Fair:      {report['Fair']}")
            print(f"Poor:      {report['Poor']}")

            # List bridges missing recent inspections
            print("\n Bridges not inspected in the last two years:")
            if report["not_inspected_last_2_years"]:
                for bridge in report["not_inspected_last_2_years"]:
                    print(f"Bridge ID: {bridge.bridge_id} | "
                          f"Name: {bridge.name}")
            else:
                print("All bridges are up to date.")

        # Search and filter bridge
        elif choice == "7":
            # Accept user keyword and perform a case-insensitive search
            keyword = input("Enter search keyword: ")
            bridges = system.search_bridge(keyword)

            # Output results found across any bridge attributes
            if bridges:
                print("\n SEARCH RESULTS")
                for bridge in bridges:
                    print(bridge)
            else:
                print("No bridges found")

        # Update bridge information
        elif choice == "8":
            # Request ID of bridge to be modified
            bridge_id = input("Enter bridge ID to update: ")

            # Guide user on partial updates
            print("Leave blank to keep existing value.")
            name = input("New name: ").strip()
            location = input("New location: ").strip()
            bridge_type = input("New bridge type: ").strip()
            year_text = input("New year built: ").strip()

            # Validate optional year input
            year_built = None
            if year_text.isdigit():
                year_built = int(year_text)

            # Commit changes to the bridge object
            updated = system.update_bridges(
                bridge_id,
                name=name,
                location=location,
                bridge_type=bridge_type,
                year_built=year_built
            )

            # Verify if update was successful
            if updated:
                print("Bridge updated successfully.")
            else:
                print("Bridge not found. Update not completed.")

        # Save and Exit
        elif choice == "9":
            # Convert data to JSON file before closing
            system.save_bridges()
            print("Bridge Data saved. Goodbye!")
            break

        else:
            # Handle invalid numeric input from menu
            print("Invalid option. Please choose between 1 and 9.")


# Test entry point
if __name__ == "__main__":
    main()