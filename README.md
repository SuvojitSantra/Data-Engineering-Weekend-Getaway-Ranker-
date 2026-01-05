# Weekend Getaway Ranker

A recommendation engine for local travel based on the Travel Dataset (India's Must-See Places). This project ranks top weekend destinations from a given source city based on distance, rating, and popularity.

## Project Structure

- `ranker.py`: The main Python script implementing the recommendation algorithm.
- `requirements.txt`: List of dependencies.
- `Top Indian Places to Visit.csv`: The dataset used for recommendations.
- `sample_output.txt`: Sample output generated for Kolkata, Delhi, and Mumbai.

## Features

- **Source City Input**: Accepts a source city to find gateways from.
- **Ranking Algorithm**: Ranks destinations based on a weighted score of:
    - Rating (40%)
    - Popularity (30%)
    - Distance (30%) - *Note: Distances are simulated for this project.*
- **Data Cleaning**: Handles missing values and normalizes data for fair scoring.

## Setup and Usage

1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Run the Script**:
    ```bash
    python ranker.py
    ```
    This will generate recommendations for test cities and save them to `sample_output.txt`.

## Algorithm Details

The ranking score is calculated as follows:
`Final_score = (0.4 * Rating_norm) + (0.3 * Popularity_norm) + (0.3 * Distance_score)`

Where `Distance_score` is inversely proportional to distance (closer is better).
