BRIDGE MANAGEMENT SYSTEM

PROGRAM EXECUTION ALGORITHM

A. Start the Program
    Ensure Python is installed on the system.
    Ensure all program files are located in the same directory: inspection.py, bridge.py, file_handler.py,      bridge_management_system.py, main.py

B. Launch the Program
    Open a terminal
    Navigate to the folder containing the program files.
    Execute the program using the command: python main.py

C. Load Existing Data
    When the program starts, it automatically checks for a saved data file named registered_bridges.json.
    If the file exists, previously saved bridge and inspection data is loaded and reconstructed into objects.
    If the file does not exist, the program starts with empty data.

D. Display the Main Menu
    The program displays a menu with numbered options (1 to 9).
    The menu allows the user to interact with the system.

E. Select a Menu Option
    Enter a number between 1 and 9.
    The program validates the input to ensure it is within the allowed range.

F. Perform Selected Operation
    Depending on the selected choice, the program performs one of the following:

1. Add a new bridge by collecting bridge details
    The bridge is stored in the system if the ID is unique.
2. Record a new inspection for an existing bridge.
    The inspection details are stored under the selected bridge.
3. Display all bridges currently stored in the system.

4. Display the full inspection history for a selected bridge.

5. Identify and display bridges requiring urgent maintenance based on condition scores and a user-defined threshold.

6. Generate and display a summary report showing: Total number of bridges, Average condition score, Condition category breakdown, Bridges not inspected in the last two years

7. Search and filter bridge by keywords matching ID, name, location, year, or type.

8. Update bridge information for an existing bridge.

9. Save and Exit.

G. Repeat Menu Loop
    After completing an operation, the program returns to the main menu.
    The user may continue selecting options until they choose to exit.

H. Save Data and Exit
    When the user selects option 9 (Save and Exit):
    All bridge and inspection data is saved to registered_bridges.json.
    The program terminates safely.

I. End of Program
    The program stops execution.
    Saved data will be available the next time the program is run.

NOTES
All numeric input is validated before processing.
The program prevents invalid menu selections.
Data persistence ensures no data is lost between runs.