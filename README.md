# UnitedScout
Data-driven football recruitment 

# User Manual

### Insallation
Open up the UnitedScout project folder in PyCharm or any other Python development environment.
Open the terminal and install the required python packages which is listed in the requirements.txt file.

### Data Preparation
Make sure the dataset are located in the data/raw/folder: Player_seasons.csv and players.csv.
The following command is used to clean, process and combine the datasets: python -m src.data_processing -> This will generate the processed dataset in the data/processed/unitedscout_players.csv.

### Starting the Application
python -m streamlit run app.py -> will start and run the application in your web browser. If that doesn´t work visit this link: http://localhost:8501

### Using UnitedScout 
Use the requirement filters in the sidebar in order to define your recruitment requirements:
- Budget: Enter the maximum estimated value in euro s
- Position: Select the desired position for a player
- Sub-Position: Select a more specific position 
- Tactical Profile: Select the desired playing style 
- Age: Enter minimum and maximum age 
- League: Select one or multiple leagues to search for players

The results will automatically be updated when the recruitment criteria changes. 

When a tactical profile is selected, eligible players are ranked in order of their suitability score. 

The filters are optional and can be reset at any time if needed.

### Understanding the Results
The Results table displays the relevant player information. Inculding information such as age, club, league, position, estimated market value and minutes played. 

The suitability score ranges from 0 to 100 and the higher score indicates a better statistical fit for the selected tactical profile.

The tactical profiles require:
- Minimum of 900 minutes played (in order to have representative stats)
- Available statistics for the selected tactical profile
- No changes of club within the included season data

The suitability score is a relative measure and should be used as decision support rather than a definitive assessment of player quality.

### Example Recruitment scenario:
A recruitment manager is looking for an attacking right-back with a maximum budget of €20 million:
- Set max budget to 20 million
- Select Defender
- Select Right-back
- Select Attacking full-back
- Review the ranked list of recruitment candidates

The recruitment manager can then identify suitable players for further scouting.

### Running the Tests
In order to verify the functionality of the system: 
python -m pytest

The project contains 25 automated tests covering data cleaning, data processing, player matching, statistical calculations and tactical ranking.

### Stopping the application
In order to stop the application -> Ctrl + C in the terminal.



