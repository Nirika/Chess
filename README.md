# Python Chess Game with Data Analytics

A Python-based chess project combining a chess game with move-data analysis and visualization.

## Features
- Chess game using Python and Pygame.
- Chess move data collection.
- Saves moves and board positions in CSV format.
- Analyzes White and Black moves.
- Generates charts using Matplotlib and Seaborn.


## Technologies Used
- Python 3.13
- Pygame
- python-chess
- Pandas
- Matplotlib
- Seaborn

## Project Files
- `main.py` – Chess game.
- `analysis.py` – Collects chess moves.
- `visualization.py` – Analyzes data and generates charts.
- `chess_analysis.csv` – Chess move dataset.
- `player_moves.png` – Player move count chart.
- `move_sequence.png` – Move sequence chart.
- `player_distribution.png` – Move distribution pie chart.

## How to Run

Install the required libraries:

    py -3.13 -m pip install pygame chess pandas matplotlib seaborn

Run the chess game:

    py -3.13 main.py

Collect chess data:

    py -3.13 analysis.py

Generate charts:

    py -3.13 visualization.py

    ## Project Visualizations

### Player Move Count
![Player Moves](player_moves.png)
![Player Moves](./player_moves.png)

### Move Sequence
![Move Sequence](move_sequence.png)

### Player Move Distribution
![Player Distribution](player_distribution.png)
