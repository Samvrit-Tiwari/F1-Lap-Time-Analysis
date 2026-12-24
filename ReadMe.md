# F1 Lap Time Analysis

A lightweight Python script that fetches Formula 1 session data from the [OpenF1 API](https://openf1.org/) to analyze driver lap times, calculate averages, and identify the fastest lap of a race.

## Features

- Fetches live/historical session keys, driver details, and lap timing data directly from OpenF1.
- Maps driver numbers to their full names.
- Calculates and displays each driver's **fastest lap time** (with lap number) and **average lap time**.
- Identifies and highlights the **overall fastest lap** of the entire session.

## Prerequisites

- Python 3.7+
- `pandas`
- `numpy`

*(Uses Python's built-in `urllib` and `json` modules for API requests.)*

## Installation

1. Clone or download this repository.
2. Install the required dependencies:

```bash
pip install pandas numpy
```

## Usage

Run the script directly to analyze the default session configured in the `__main__` block (currently set to the 2026 UAE Race):

```bash
python lap_time_analysis.py
```

*(Replace `lap_time_analysis.py` with your actual filename.)*

### Customizing the Session

You can analyze any other F1 session supported by OpenF1 by changing the parameters passed to `lap_time_analysis`:

```python
if __name__ == '__main__':
    # Arguments: (year, country_code, session_name)
    session = lap_time_analysis(2026, "UAE", "Race")
    session.init_session_data()
    session.race_highlights()
```

### Example Output

```text
Driver Name: Max VERSTAPPEN
Fastest Lap Time was 85.637s in the lap number 48
Avg lap time for Max VERSTAPPEN was 88.142s

Driver Name: Lando NORRIS
Fastest Lap Time was 85.812s in the lap number 51
Avg lap time for Lando NORRIS was 88.319s

...

Fastest Lap in the entire race was made by Max VERSTAPPEN in 85.637s on his 48th lap.
```

## Class Overview (`lap_time_analysis`)

| Method | Description |
| :--- | :--- |
| `load_session_id()` | Queries `/v1/sessions` to retrieve the `session_key` for the specified year, country, and session. |
| `load_lap_data()` | Fetches all lap records for the session from `/v1/laps` into a DataFrame. |
| `load_driver_data()` | Fetches driver metadata from `/v1/drivers` into a DataFrame. |
| `driver_name_mapping()` | Maps each driver number to their full name. |
| `drive_lap_time_mapping()` | Organizes lap durations into a dictionary keyed by driver number. |
| `init_session_data()` | Runs all loading and mapping methods in sequence. |
| `get_driver_name(driver_number)` | Returns the formatted full name for a given driver number. |
| `race_highlights(laps=True)` | Prints per-driver fastest/average lap stats and the overall fastest lap. |

## API Reference

Data is sourced from the public [OpenF1 API](https://api.openf1.org/v1/):
- `/sessions`
- `/laps`
- `/drivers`

## Known Limitations / Future Improvements

- **Null/NaN values:** Out-laps, safety car laps, or DNFs with missing `lap_duration` values may affect `min()` or `mean()` calculations (or raise errors if uncleaned).
- **Ordinal suffixes:** Lap numbers ending in `11`, `12`, or `13` currently display as `11st`, `12nd`, `13rd` instead of `11th`, `12th`, `13th`.
- **URL encoding:** Session names containing spaces (e.g., `"Practice 1"`) need to be URL-encoded before being passed to `urlopen`.
- **Error handling:** Adding checks for empty API responses or network timeouts would make the script more robust.

## License

This project is open source and available under the [MIT License](LICENSE).