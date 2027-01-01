# F1 Lap Time Analysis

A lightweight Python script that fetches and caches Formula 1 session data from the [OpenF1 API](https://openf1.org/) to analyze driver lap times, calculate averages, and identify the fastest lap of a session.

## Features

* Fetches live/historical session keys, driver details, and lap timing data directly from OpenF1.
* Caches fetched lap and driver DataFrames locally as `.pkl` files, allowing subsequent runs for the same session to work completely offline without redundant API calls.
* Automatically cleans missing `lap_duration` entries (e.g., out-laps or incomplete laps) before analysis.
* Calculates and displays each driver's **team**, **fastest lap time** (with lap number), and **average lap time**.
* Identifies and highlights the **overall fastest lap** of the entire session.

## Prerequisites

* Python 3.7+
* `pandas`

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
Driver: Max VERSTAPPEN (Red Bull Racing)
Fastest lap time is 85.637s in lap number 48
Average lap time is 88.142 sec

Driver: Lando NORRIS (McLaren)
Fastest lap time is 85.812s in lap number 51
Average lap time is 88.319 sec

Fastest lap of the entire session was achieved by Max VERSTAPPEN in 48th lap in just 85.637 seconds.
```

## Local Caching

On the first run for a given session, `init_session_data()` creates a local folder and stores the DataFrames as pickle files:

```text
2026-UAE-Race/
├── lap_data.pkl
└── driver_data.pkl
```

Subsequent runs for the same session load `lap_data`, `driver_data`, and `session_id` directly from these local files—no internet connection required.

## Class Overview (`LapTimeAnalysis`)

| Method | Description |
| :--- | :--- |
| `load_session_id()` | Queries `/v1/sessions` (with URL-encoded parameters) to retrieve the `session_key` for the specified year, country, and session. |
| `load_lap_data()` | Fetches all lap records for the session from `/v1/laps` into a DataFrame and drops rows with missing `lap_duration`. |
| `load_driver_data()` | Fetches driver metadata (names, teams, driver numbers) from `/v1/drivers` into a DataFrame. |
| `store_race_data()` | Creates a session folder and saves `lap_data` and `driver_data` as `.pkl` files. |
| `init_session_data()` | Loads cached `.pkl` files offline if available; otherwise runs the API loading methods in sequence and caches the results. |
| `race_highlights(laps=True)` | Prints per-driver fastest/average lap stats and the overall fastest lap of the session. |

## API Reference

Data is sourced from the public [OpenF1 API](https://api.openf1.org/v1/):

* `/sessions`
* `/laps`
* `/drivers`

## Known Limitations / Future Improvements

* **Error handling:** Adding checks for empty API responses, invalid session parameters, or network timeouts would make the script more robust.

## License

This project is open source and available under the [MIT License](LICENSE).