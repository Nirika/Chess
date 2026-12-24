import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load chess data
df = pd.read_csv("chess_analysis.csv")

print("\n===== CHESS DATA ANALYSIS =====")
print(df.head())

move_percentage = df["Player"].value_counts(normalize=True) * 100
print("\n===== PLAYER MOVE PERCENTAGE =====")
print(move_percentage.round(2))

print("\nTotal Moves:", len(df))
print("\nPlayer Move Count:")
print(df["Player"].value_counts())

# Move count chart
sns.countplot(data=df, x="Player")
plt.title("Chess Moves by Player")
plt.xlabel("Player")
plt.ylabel("Number of Moves")
plt.savefig("player_moves.png")
plt.show()

# Move sequence chart
plt.figure(figsize=(12, 5))
sns.countplot(data=df, x="Move", hue="Player")
plt.title("Chess Move Sequence")
plt.savefig("move_sequence.png")
plt.show()

print("\nAnalysis completed successfully!")

# White vs Black Pie Chart
plt.figure(figsize=(6, 6))

df["Player"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%",
    title="White vs Black Move Distribution"
)

plt.ylabel("")
plt.savefig("player_distribution.png")
plt.show()

# Chess Analytics Summary Report
print("\n===== CHESS ANALYTICS SUMMARY =====")
print("Total Moves:", len(df))
print("White Moves:", (df["Player"] == "White").sum())
print("Black Moves:", (df["Player"] == "Black").sum())
print("Unique Positions:", df["Position"].nunique())

print("\nAll files generated:")
print("1. player_moves.png")
print("2. move_sequence.png")
print("3. player_distribution.png")
print("4. chess_analysis.csv")