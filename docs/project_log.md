# UnitedScout - Project Development Log

## Purpose and Scope
This log documents some selected stages of the UnitedScout development process, including technical investigations, design decisions, data quality assessment, testing and reflections.

The log was maintained periodically and does not represent a complete chronological record of all the processes and activities. All the changes are documented through GitHub commits and pull request history. 

The purpose of this log is to preserve important findings, decisions and lessons learned during the development and provide additional supporting material for the final project.


### The start of the log
After correcting the cleaning function the % went from 86,79% to 92,48% match.
202 player names -> still unmatched across the datasets. (naming conventions, alternative names)
next -> use the standardized names and maybe birth yeat in order to improve reliability.


Player Matching and Ambiguous Matches

To improve the reliability of the dataset integration, we created a matching function that combines standardized player names and birth years.

The method produced the following results:

Total unique matching keys: 2,688

Unique matches: 2,468

Unmatched keys: 214

Ambiguous matching keys: 6

Matching rate: 91.82%

Further investigation revealed that different players can share both the same name and birth year.

For example, two players named Vitinha were born in 2000 but played for different clubs and had estimated market values of €140 million and €8 million.

This demonstrates how incorrect data integration could lead to misleading recruitment recommendations and financial decisions.

Club information was investigated as an additional method for distinguishing ambiguous player matches. However, differences in club naming conventions and potential player transfers make club information unsuitable as a mandatory matching criterion for all players.


## 7 December
## Data Integration and Handling Repeated Players

### Data Integration

The Top 5 Football and Transfermarkt datasets were successfully merged using matching keys based on standardized player names and birth years.

The merged dataset contained 2,607 rows, 36 columns and 2,468 unique player IDs. Only unambiguous matching keys were included to reduce the risk of incorrect player identification.

### Investigation of Repeated Players

The merged dataset was investigated to identify duplicate rows and repeated player IDs.

Results:

- Identical duplicate rows: 0
- Players with multiple rows: 139
- Players with different teams: 139
- Players with repeated rows for the same team: 0

The investigation showed that repeated player IDs were associated with different teams during the 2025/2026 season.

### Design Decision

For the initial version of UnitedScout, we decided to retain the performance record with the highest number of playing minutes for each player.

This approach simplifies data processing and ensures that each player ID appears only once in the scouting application.

After processing:

- Unique player IDs: 2,468
- Removed rows: 139
- Remaining repeated player IDs: 0

No unique player IDs were lost during this process.

### Limitations and Future Improvements

The selected approach does not capture complete season statistics for players who represented multiple clubs. This may affect player rankings, league filtering and minimum playing-time requirements.

Aggregating performance statistics across multiple clubs could be implemented as a future backlog item.

The original datasets remain unchanged.



## Missing Value Analysis After Data Integration

After merging the datasets and handling repeated player IDs, we investigated missing values in the combined dataset containing 2,468 unique player IDs.

Key findings:

- Market value: 103 missing values (4.17%).
- Contract expiration date: 258 missing values (10.45%).
- Preferred foot: 24 missing values (0.97%).
- Height: 32 missing values (1.30%).
- Selected Understat statistics: 117 missing values per column (4.74%).
- Selected SofaScore statistics: 30 missing values per column (1.22%).
- Top speed: 103 missing values (4.17%).
- Age and position information: no missing values.

### Design Decision

We decided to retain all 2,468 player records and handle missing values during filtering, ranking and presentation.

Players with missing market values will be excluded from budget-based searches. Players with missing performance statistics will be excluded from rankings that require those specific statistics.

Missing values will not automatically be replaced with zero, as this could lead to misleading recruitment recommendations.

## Player Position Analysis

We investigated three position columns from the combined dataset:

- `pos` from Top 5 Football.
- `position` from Transfermarkt.
- `sub_position` from Transfermarkt.

The investigation identified four main position categories and thirteen detailed position categories in Transfermarkt.

All detailed position categories were consistent with their corresponding main positions.

### Design Decision

We decided to use Transfermarkt's existing position categories for general and detailed position filtering in UnitedScout.

The original position information from Top 5 Football will also be retained to preserve information about players who have played in multiple positions.

No additional position standardization was considered necessary for the initial version of the application.

### Performance Normalization and Data Quality

To improve the comparability of player performances, we implemented a reusable function called `calculate_per_90()`. The function converts performance statistics into values per 90 minutes and handles missing values, zero playing minutes and negative playing minutes.

Nine unit tests were created to verify the functionality of the calculation function. All 20 unit tests in the project passed successfully.

Before applying the function, we investigated playing minutes from FBref and SofaScore. We identified differences between the two data sources and therefore decided to use playing minutes from the same source as the corresponding performance statistic.

We also investigated players who had represented multiple clubs during the season. The investigation revealed that identical SofaScore statistics appeared across different club records for the sampled players, making it difficult to determine which club or period the statistics represented.

To reduce the risk of misleading player rankings, we introduced a Boolean column called `multi_club`. We decided to retain all 139 players with multiple club records but set their newly calculated SofaScore statistics to missing values.

Six new performance columns were created:

- `goals_p90`
- `assists_p90`
- `dribbles_p90`
- `crosses_p90`
- `tackles_p90`
- `interceptions_p90`

The resulting dataset contains 2,468 unique players and 43 columns. Goals and assists per 90 minutes have complete data coverage, while the four calculated SofaScore statistics have a data coverage of 93.27%.

Missing or uncertain statistics were retained as missing values rather than replaced with zero, since zero would incorrectly suggest that the player had not



### Dataset Export and Verification

Before exporting the processed dataset, we investigated the data types of all 43 columns. The existing data types were considered suitable for the planned filtering and ranking functionality.

We decided to retain the original column names to maintain traceability to the original data sources and avoid unnecessary complexity.

The processed dataset was exported to `data/processed/unitedscout_players.csv` using the Pandas `to_csv()` method.

To verify the export, we imported the generated CSV file and checked its dimensions, unique player IDs, duplicate player IDs and missing market values.

The verification confirmed:

- 2,468 rows and 43 columns.
- 2,468 unique player IDs.
- No duplicate player IDs.
- 103 players with missing market values.
- 2,365 players with available market values.

The checked properties remained unchanged after the export.

The original datasets remain unchanged. The processed dataset is excluded from Git through the `.gitignore` file, allowing each team member to generate the dataset locally using the same source files and Python code.


## Refactoring and Verification of the Data Processing Pipeline

The data processing code was refactored into separate functions, with each function responsible for a specific part of the data processing pipeline.

Following feedback from the lecturer, a main() function was implemented to organize the execution of the different functions in the correct order.

The `if __name__ == "__main__":` statement was added to allow individual functions to be imported without automatically executing the entire data processing pipeline.

The purpose of the refactoring was to improve:

- Code readability and organization.
- Separation of responsibilities.
- Maintainability.
- Reusability of individual functions.
- Testability.

No existing data processing rules or calculations were intentionally changed.

### Verification results

- The complete data processing pipeline executed successfully.
- The exported dataset still contained 2,468 unique players and 43 columns.
- No duplicated player IDs were found.
- The matching percentage remained unchanged at 91.82%.
- The exported CSV files before and after refactoring were compared using the cmp command and confirmed to be identical.
- Individual functions were successfully imported without executing the entire pipeline.
- All 20 existing unit tests passed.

The verification confirmed that the refactoring improved the structure of the code without changing the resulting dataset.

Further unit tests will be developed to verify the individual functions within the data processing pipeline.



## Unit Testing of Dataset Preparation

Four unit tests were developed using small synthetic datasets to verify the functionality of the prepare_dataset() function.

The tests verified:

- Correct filtering of the 2025/2026 season.
- Correct extraction of birth years.
- Handling of invalid birth dates.
- Handling of missing birth dates.

Synthetic datasets were used to ensure that the expected results were known before executing the tests.

All four new unit tests passed, and all 24 existing and new unit tests passed when executed together.

No changes to the data processing functionality were necessary.


## Development Summary
Following the completion of the data processing pipeline, the remaining development activities focused on implementing the core recruitment functionality and user interface.

The following functionality was implemented:
- Interactive web application through Streamlit
- Budget, position, sub-position, age, league filters
- dynamic selection of tactical profiles
- 15 tactical profiles
- weighted suitability score
- Min and Max normalization 
- Minimum playing minutes requirements for tactical profile
- exclution of multi club players and missing stats
- Automatic ranking 
- Reset button

### Final testing and verification
Integration test was developed in order to verify the functionality of the 15 tactical profiles. The test included verification of the statistical weights, scoring range, ranking order, data quality, budget filter, and score consistency. 
All the 25 automated tests passed successfully before the final merge.

### Project Backlog, Scope and future Development
We focused on developing a functional web application that fulfilled our user stories. Based on the time available on our project we added a few ideas for our application to our project backlog for future development of our project.

- Player comparison: Allows users to compare selected candidates 
- Detailed player profiles: More detailed player information and performance statistics.
- Validation of the tactical weights?: maybe get verification from a recruitment specialist for our weights for tactical profiles.
- Improve Multi Club data handling: Include and combine data across multiple clubs.
- Goalkeeper ranking: Introduce goalkeeper specific statistics and tactical profiles
  - Improving player matching: Improve matching coverage without compromising the reliability of the data
  - League strenght adjustments: Account for differences in the competitive levels between the different leagues.
  - Automated data updates?
  
The project backlog can be reviewed and updated based on user feedback, business requirements and available development resources.


### Documentation
User Manual was added to the README file in order to provide instruction for installation, data preperation, application execution, recruitment filtering and automated testing. 

The final project report provides a consolidated description of the business problem, user stories, development process, design decisions, verification, validation and lession learned. 
