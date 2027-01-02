# F1 Lap Time Analysis

A lightweight Python script that fetches and caches Formula 1 session data from the [OpenF1 API](https://openf1.org/) to analyze driver lap times, calculate averages, and identify the fastest lap of a session.

## Features

- Fetches live/historical session keys, driver details, and lap timing data directly from OpenF1.
- Caches fetched lap and driver DataFrames locally as `.json` files inside a `data/` directory, allowing subsequent runs for the same session to work completely offline without redundant API calls.
- Automatically cleans missing `lap_duration` entries (e.g., out-laps or incomplete laps) before analysis.
- Calculates and displays each driver's **team**, **fastest lap time** (with lap number), and **average lap time**.
- Identifies and highlights the **overall fastest lap** of the entire session with properly formatted ordinal lap numbers (e.g., `1st`, `2nd`, `48th`).

## Prerequisites

- Python 3.11+
- `pandas` (pinned to `3.1.2` in `requirements.txt`)
- `pytest` *(optional, for running unit tests)*

*(Uses Python's built-in `urllib`, `json`, `os`, and `pathlib` modules for API requests and local file handling.)*

## Installation

1. Clone or download this repository.
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the script directly to analyze the default session configured in the `__main__` block (currently set to the 2026 UAE Race):

```bash
python main.py
```

### Customizing the Session

You can analyze any other F1 session supported by OpenF1 by changing the parameters passed to `LapTimeAnalysis`:

```python
if __name__ == '__main__':
    # Arguments: (year, country_code, session_name)
    session = LapTimeAnalysis(2026, "UAE", "Race")
    session.init_session_data()
    session.race_highlights()
```

### Example Output

```text
Driver: Isack HADJAR (Red Bull Racing)
Fastest lap time is 88.109s in lap number 40
Average lap time is 91.049 sec

Driver: Kimi ANTONELLI (Mercedes)
Fastest lap time is 88.226s in lap number 46
Average lap time is 90.678 sec

Driver: George RUSSELL (Mercedes)
Fastest lap time is 87.850s in lap number 40
Average lap time is 90.804 sec

Driver: Max VERSTAPPEN (Red Bull Racing)
Fastest lap time is 87.335s in lap number 36
Average lap time is 90.638 sec

Driver: Lewis HAMILTON (Ferrari)
Fastest lap time is 87.508s in lap number 44
Average lap time is 90.912 sec

Driver: Lando NORRIS (McLaren)
Fastest lap time is 87.949s in lap number 33
Average lap time is 90.789 sec

Driver: Oscar PIASTRI (McLaren)
Fastest lap time is 88.070s in lap number 37
Average lap time is 90.669 sec

Driver: Charles LECLERC (Ferrari)
Fastest lap time is 87.970s in lap number 45
Average lap time is 90.933 sec

Driver: Liam LAWSON (Racing Bulls)
Fastest lap time is 89.659s in lap number 24
Average lap time is 92.049 sec

Driver: Gabriel BORTOLETO (Audi)
Fastest lap time is 89.754s in lap number 35
Average lap time is 92.984 sec

Driver: Pierre GASLY (Alpine)
Fastest lap time is 90.027s in lap number 18
Average lap time is 91.920 sec

Driver: Alexander ALBON (Williams)
Fastest lap time is 88.532s in lap number 45
Average lap time is 92.741 sec

Driver: Nico HULKENBERG (Audi)
Fastest lap time is 88.816s in lap number 43
Average lap time is 92.125 sec

Driver: Rafael CAMARA (Haas F1 Team)
Fastest lap time is 88.799s in lap number 45
Average lap time is 92.713 sec

Driver: Oliver BEARMAN (Haas F1 Team)
Fastest lap time is 88.953s in lap number 47
Average lap time is 92.072 sec

Driver: Carlos SAINZ (Williams)
Fastest lap time is 89.357s in lap number 48
Average lap time is 92.674 sec

Driver: Franco COLAPINTO (Alpine)
Fastest lap time is 88.587s in lap number 39
Average lap time is 92.111 sec

Driver: Fernando ALONSO (Aston Martin)
Fastest lap time is 89.172s in lap number 39
Average lap time is 92.728 sec

Driver: Lance STROLL (Aston Martin)
Fastest lap time is 89.479s in lap number 41
Average lap time is 93.063 sec

Driver: Valtteri BOTTAS (Cadillac)
Fastest lap time is 91.568s in lap number 4
Average lap time is 94.656 sec

Driver: Sergio PEREZ (Cadillac)
Fastest lap time is 90.157s in lap number 39
Average lap time is 94.085 sec


Fastest lap of the entire session was achieved by Max VERSTAPPEN in 36th lap in just 87.335 seconds.
```

## Local Caching

On the first run for a given session, `init_session_data()` creates a session folder inside `data/` and stores the DataFrames as JSON files:

```text
data/
└── 2026-UAE-Race/
    ├── lap_data.json
    └── driver_data.json
```

Subsequent runs verify that both `lap_data.json` and `driver_data.json` exist and load them directly from disk—no internet connection required.

## Testing

Unit tests are located in `test_main.py` (currently covering ordinal lap number formatting). Run them using `pytest`:

```bash
pytest
```

## Class Overview (`LapTimeAnalysis`)

| Method | Description |
| :--- | :--- |
| `load_session_id()` | Queries `/v1/sessions` (with URL-encoded parameters) to retrieve the `session_key` for the specified year, country, and session. |
| `load_lap_data()` | Fetches all lap records for the session from `/v1/laps` into a DataFrame and drops rows with missing `lap_duration`. |
| `load_driver_data()` | Fetches driver metadata (names, teams, driver numbers) from `/v1/drivers` into a DataFrame. |
| `store_race_data()` | Creates `data/<year>-<country_code>-<session_name>/` and saves `lap_data` and `driver_data` as `.json` files. |
| `ordinal(lap_number)` | Formats an integer lap number with its English ordinal suffix (e.g., `1` → `"1st"`, `11` → `"11th"`, `102` → `"102nd"`). |
| `init_session_data()` | Loads cached `.json` files offline if both exist; otherwise runs the API loading methods in sequence and caches the results. |
| `race_highlights(laps=True)` | Prints per-driver fastest/average lap stats and the overall fastest lap of the session. |

## API Reference

Data is sourced from the public [OpenF1 API](https://api.openf1.org/v1/):

- `/sessions`
- `/laps`
- `/drivers`

## Known Limitations / Future Improvements

- **Error handling:** Adding checks for empty API responses, invalid session parameters, or network timeouts would make the script more robust.

## License

This project is open source and available under the [MIT License](LICENSE).