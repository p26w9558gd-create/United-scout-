## 4 desember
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
