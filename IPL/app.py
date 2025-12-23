from flask import Flask, render_template, request
import matplotlib.pyplot as plt
import os

app = Flask(__name__)

# ------------------ Sample Data ------------------

team_stats = {
    "RCB": {"Runs": [50, 120, 90, 180], "Wins": 3, "Losses": 1},
    "MI": {"Runs": [60, 100, 110, 90], "Wins": 2, "Losses": 2},
    "CSK": {"Runs": [70, 130, 95, 150], "Wins": 3, "Losses": 1},
    "GT": {"Runs": [55, 115, 85, 140], "Wins": 2, "Losses": 2}
}

player_stats = {
    "Virat": {"Runs": [50, 100, 80, 120], "StrikeRate": [120, 110, 115, 130]},
    "Rohit": {"Runs": [40, 90, 70, 100], "StrikeRate": [115, 105, 110, 120]},
    "Jadeja": {"Wickets": [2, 3, 1, 4], "Economy": [7, 6.5, 7.2, 6.8]},
    "Bumrah": {"Wickets": [1, 2, 3, 2], "Economy": [6, 5.8, 6.5, 6.2]}
}

# ------------------ Functions to Create Charts ------------------

def create_team_chart(team_name):
    stats = team_stats[team_name]["Runs"]
    plt.figure(figsize=(6,4))
    plt.plot(range(1,len(stats)+1), stats, marker='o', color='blue')
    plt.title(f"{team_name} Runs per Match")
    plt.xlabel("Match")
    plt.ylabel("Runs")
    if not os.path.exists("static/charts"):
        os.makedirs("static/charts")
    plt.savefig(f"static/charts/{team_name}_chart.png")
    plt.close()

def create_player_chart(player_name):
    stats = player_stats[player_name]
    plt.figure(figsize=(6,4))
    
    if "Runs" in stats:  # Batsman
        plt.plot(range(1,len(stats["Runs"])+1), stats["Runs"], marker='o', color='green')
        plt.title(f"{player_name} Runs per Match")
        plt.xlabel("Match")
        plt.ylabel("Runs")
    else:  # Bowler
        plt.plot(range(1,len(stats["Wickets"])+1), stats["Wickets"], marker='o', color='red')
        plt.title(f"{player_name} Wickets per Match")
        plt.xlabel("Match")
        plt.ylabel("Wickets")
    
    if not os.path.exists("static/charts"):
        os.makedirs("static/charts")
    plt.savefig(f"static/charts/{player_name}_chart.png")
    plt.close()

# ------------------ Flask Routes ------------------

@app.route("/")
def welcome():
    return render_template("welcome.html")

@app.route("/home")
def home():
    return render_template("home.html")

@app.route("/teams")
def teams():
    return render_template("teams.html")

@app.route("/team_stats")
def team_stats_route():
    team_name = request.args.get("team")
    create_team_chart(team_name)
    return render_template("team_stats.html", team=team_name)

@app.route("/players")
def players():
    return render_template("players.html")

@app.route("/player_stats")
def player_stats_route():
    player_name = request.args.get("player")
    create_player_chart(player_name)
    return render_template("player_stats.html", player=player_name)

if __name__ == "__main__":
    app.run(debug=True)
