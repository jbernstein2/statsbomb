import pandas as pd
import numpy as np
from collections import defaultdict

# Read all CSV files
files = {
    'passes': 'BrooklynFC-Passes.csv',
    'shots': 'BrooklynFC-Shots.csv',
    'recoveries': 'BrooklynFC-Recoveries.csv',
    'dribbles': 'BrooklynFC-Dribbles.csv',
    'crosses': 'BrooklynFC-Crosses.csv',
    'all_events': 'BrooklynFC-AllEvents.csv'
}

dfs = {}
for key, file in files.items():
    try:
        dfs[key] = pd.read_csv(file)
    except Exception as e:
        print(f"Error reading {file}: {e}")

# Initialize stats dictionary
player_stats = defaultdict(lambda: {
    'position': [],
    'forward_passes': 0,
    'total_passes': 0,
    'attacking_half_recoveries': 0,
    'touches_attacking_third': 0,
    'penalty_area_through_passes': 0,
    'penalty_area_through_dribbles': 0,
    'red_zone_touches': 0,
    'red_zone_shots': 0,
    'possession_lost_defensive_half': 0,
    'possession_lost_total': 0,
    'passes_to_attacking_third': 0,
    'open_play_crosses': 0,
    'successful_open_play_crosses': 0,
    'processed_events': set()  # Track processed events to avoid double counting
})

# Define field regions
def is_red_zone(x, y):
    """Return True if in red zone - penalty box or close shooting area"""
    return (pd.notna(x) and pd.notna(y) and 
            100< x < 110 and 20 < y < 60)

#calculate player stats

### forward passes
#use the forward pass boolean column to filter the passes dataframe and count the number of forward passes for each player. Update the player_stats dictionary with the counts.
#count total passes for each player by counting the number of rows in the passes dataframe for each player. Update the player_stats dictionary with the counts.
#find percent forward pass by dividing the number of forward passes by the total passes for each player and multiply by 100. Update the player_stats dictionary with the percentage.

### forward first pass from outside of the box
#use the passes dataframe to filter for passes that are forward and originate from outside the penalty area. Count the number of such passes for each player and update the player_stats dictionary with the counts.

### attacking half recoveries
#use the recoveries dataframe to filter for recoveries that occur in the attacking half. Count the number of such recoveries for each player and update the player_stats dictionary with the counts.

### touches in attacking third
#use all events dataframe to filter for touches that occur in the attacking third. Count the number of such touches for each player and update the player_stats dictionary with the counts.
#make sure to avoid double counting by checking if the event has already been processed for that player. Update the player_stats dictionary with the counts.

### passes to the final third
#use the "to the attacking third" boolean column in the passes dataframe to filter for passes that go to the attacking third. Count the number of such passes for each player and update the player_stats dictionary with the counts.

### passes to the penalty area
#use the "to the penalty area" boolean column in the passes dataframe to filter for passes that go to the penalty area. Count the number of such passes for each player and update the player_stats dictionary with the counts.

### penalty entry dribbles
#use the dribbles dataframe to filter for dribbles that enter the penalty area.

### touches in the red zone
#use the all events dataframe to filter for touches that occur in the red zone. Count the number of such touches for each player and update the player_stats dictionary with the counts.
#make sure to avoid double counting by checking if the event has already been processed for that player. Update the player_stats dictionary with the counts.

### shots in the red zone
#use the shots dataframe to filter for shots that occur in the red zone. Count the number of such shots for each player and update the player_stats dictionary with the counts.

### possession lost
#use the passes data frame to filter for passes that are unsuccessful
#prompt the user to manually input the turnover counts for each player
#use all events dataframe to filter for dispossessed events and count the number of such events for each player. Update the player_stats dictionary with the counts.
#add the values of turnovers, dispossed, and failed passes

### possession lost in the defensive half
#use the passes dataframe to filter for passes that are unsuccessful and occur in the defensive half. Count the number of such passes for each player and update the player_stats dictionary with the counts.
#prompt the user to manually input the turnover counts for each player
#use all events dataframe to filter for dispossessed events that occur in the defensive half and count the number of such events for each player. Update the player_stats dictionary with the counts.
#add the values of turnovers, dispossed, and failed passes

### open play crosses
#use the crosses dataframe to filter for crosses that are open play. Count the number of such crosses for each player and update the player_stats dictionary with the counts.

### successful open play crosses
#use the crosses dataframe to filter for crosses that are open play and successful. Count the number of such crosses for each player and update the player_stats dictionary with the counts.

### blocked crosses
#prompt the user to manually input the blocked crosses (totals) for the team

### ppda
#prompt the user to manually input the PPDA value for the team

### average position
#remind the user to include the screenshot of the teams positioning in the final report

### ultimately make a full csv file/dataframe to be compared with another team and fed into a pptx generator


