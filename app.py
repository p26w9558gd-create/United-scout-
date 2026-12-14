import streamlit as st
from src.data_loader import load_players
from src.scouting import (
    filter_players,
    tactical_weights,
    calculate_suitability_score,
    rank_players
)

# Reset all filters
def reset_filters():
    st.session_state["budget"] = None
    st.session_state["position"] = "All positions"
    st.session_state["sub_position"] = "All sub-positions"
    st.session_state["tactical_profile"] = "No tactical preference"
    st.session_state["min_age"] = None
    st.session_state["max_age"] = None
    st.session_state["leagues"] = []

# The main application
def main():
   #configure page layout
   st.set_page_config(page_title= "UnitedScout", layout="wide")
   st.title("UnitedScout")
   st.subheader("Data-driven football recruitment")

   # Loading the processed player dataset
   players = load_players()

   # Create the sidebar
   st.sidebar.header("Recruitment filters")


   # Optional Maximum recruitment budget
   budget = st.sidebar.number_input(
       "Maximum budget (€ million)",
       min_value = 1,
       max_value = 300,
       value = None,
       step = 5,
       placeholder= "No budget limit",
       key = "budget"
   )

   if budget is not None:
       budget_eur = budget * 1000000
   else:
       budget_eur = None

    # Defining the available position
   positions = {
       "All positions": "All positions",
       "Attacker": "Attack",
       "Midfielder": "Midfield",
       "Defender": "Defender",
       "Goalkeeper": "Goalkeeper"
   }

   # Select the preferred position
   selected_position = st.sidebar.selectbox(
       "Position",
       list(positions.keys()),
       key = "position"
   )

   # Getting the corresponding position in the dataset
   selected_position = positions[selected_position]

    # Get relevant players based on position picked
   if selected_position == "All positions":
       position_players = players
   else:
       position_players = players[
           players["position"] == selected_position
       ]
    # Get available sub-positions
   sub_positions = sorted(
       position_players["sub_position"].dropna().unique()
   )

   # Select the preferred sub position
   selected_sub_position = st.sidebar.selectbox(
       "sub position",
       ["All sub-positions"] + list(sub_positions),
       key = "sub_position"
   )

   # Defining tactical profiles for each sub position
   tactical_profiles = {
       "Centre-Forward": [
           "Goalscorer",
           "Creative forward"
       ],
       "Second Striker": [
           "Goalscorer",
           "Creative forward"
       ],
       "Left Winger": [
           "Fast winger",
           "Creative winger",
           "Goalscoring winger"
       ],
       "Right Winger": [
           "Fast winger",
           "Creative winger",
           "Goalscoring winger"
       ],
       "Attacking Midfield": [
           "Playmaker",
           "Goalscoring midfielder"
       ],
       "Central Midfield": [
           "Playmaker",
           "Box-to-box midfielder"
       ],
       "Defensive Midfield": [
           "Ball-winning midfielder",
           "Deep-lying playmaker"
       ],
       "Left Midfield": [
           "Playmaker",
           "Wide midfielder"
       ],
       "Right Midfield": [
           "Playmaker",
           "Wide midfielder"
       ],
       "Centre-Back": [
           "Defensive specialist",
           "Ball-playing defender"
       ],
       "Left-Back": [
           "Attacking full-back",
           "Defensive full-back"
       ],
       "Right-Back": [
           "Attacking full-back",
           "Defensive full-back"
       ],
       "Goalkeeper": []
   }

    #Get the tactical profile based on sub position
   available_profiles = ["No tactical preference"]

   if selected_sub_position in tactical_profiles:
       for profile in tactical_profiles[selected_sub_position]:
           available_profiles.append(profile)

    # Select the preferred tactical profile
   selected_profile = st.sidebar.selectbox(
       "Tactical profile",
       available_profiles,
       key = "tactical_profile"
   )

    # Minimum Age
   min_age = st.sidebar.number_input(
       "Minimum age",
       min_value = 15,
       max_value = 45,
       value = None,
       step = 1,
       placeholder= "No minimum age",
       key = "min_age"
   )

    # Maximum age
   max_age = st.sidebar.number_input(
       "Maximum age",
       min_value = 15,
       max_value = 45,
       value = None,
       step = 1,
       placeholder= "No maximum age",
       key = "max_age"
   )

   # Validate the selected age range
   if min_age is not None and max_age is not None:
       if min_age > max_age:
           st.sidebar.error("Minimum age cannot exceed maximum age.")
           st.stop()


    # Get the available leagues
   leagues = sorted(players["league"].dropna().unique())
   # Select the preferred league
   selected_leagues = st.sidebar.multiselect(
       "Leagues",
       options=list(leagues),
       placeholder="All leagues",
       key= "leagues"
   )

   # Reset button
   st.sidebar.button(
       "Reset Filters",
       on_click=reset_filters
   )

   # Check if tactical ranking is available
   ranking_available = selected_profile in tactical_weights

   # Calculate suitability scores before applying filters
   if ranking_available:
       players_for_filtering = calculate_suitability_score(
           players,
           selected_profile,
           selected_sub_position
       )
   else:
       players_for_filtering = players


    # Filter players based on selected recruitment preferences
   filtered_players = filter_players(
       players = players_for_filtering,
       budget = budget_eur,
       position = selected_position,
       sub_position = selected_sub_position,
       min_age = min_age,
       max_age = max_age,
       leagues = selected_leagues
   )

   # Rank players if tactical ranking is available
   if ranking_available:
       filtered_players = rank_players(filtered_players)

   # Creating 3 columns for key metrics
   column1, column2, column3 = st.columns(3)
   column1.metric("Players", len(filtered_players))
   column2.metric("Leagues", players["league"].nunique())
   column3.metric ("Season", "2025/2026")


    # Selecting the relevant columns to show in the website
   display_columns = [
       "player",
       "age",
       "team",
       "league",
       "sub_position",
       "market_value_in_eur",
       "playing_time_min"
   ]

   # Include suitability score when ranking is available
   if ranking_available:
       display_columns.insert(0, "suitability_score")

   # Creating the results table
   display_players = filtered_players[display_columns].copy()

    # Adding ranking numbers when tactical ranking
   if ranking_available:
       display_players.insert(
           0, "Rank", range(1, len(display_players) + 1)
       )

   # Renaming the columns in order for better presentation
   display_players = display_players.rename(columns={
       "player": "Player",
       "age": "Age",
       "team": "Club",
       "league": "League",
       "sub_position": "Position",
       "market_value_in_eur": "Market value (€)",
       "playing_time_min": "Minutes Played",
       "suitability_score": "Suitability score"
   })


   # Displaying the available players
   st.divider()
   st.header("Available players")

   # Check if any players match the selected filters
   if filtered_players.empty:
       st.warning("No players match your recruitment criteria. Try adjusting the filters.")

   st.dataframe(
       display_players,
       hide_index=True,
       column_config={
           "Market value (€)": st.column_config.NumberColumn(
               "Market value (€)",
               format = "compact"
           ),
           "Suitability score": st.column_config.NumberColumn(
               "Suitability score",
               format = "%.2f"
           )
       }
   )


if __name__ == "__main__":
    main()

