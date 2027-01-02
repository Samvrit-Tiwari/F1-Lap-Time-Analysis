from urllib.request import urlopen
from urllib.parse import urlencode
import json
import pandas as pd
import os
from pathlib import Path


class LapTimeAnalysis:
    def __init__(self, year: int, country_code: str, session_name: str): 
        self.session_id = None
        self.lap_data = None
        self.driver_data = None

        self.year = year
        self.country_code = country_code
        self.session_name = session_name

    def load_session_id(self):
        """
            This method loads session id for the given race session.
            API Used:
                openf1.org
        """
        params_session_id = {
            "year": self.year,
            "country_code": self.country_code,
            "session_name": self.session_name
        }
        query_string = urlencode(params_session_id)
        URL_session_id = f"https://api.openf1.org/v1/sessions?{query_string}"

        self.session_id = json.loads(urlopen(URL_session_id).read().decode('utf-8'))[0]['session_key']  

    def load_lap_data(self):
        """
            This method loads lap data for the given session id.
            Api Used:
                openf1.org
        """
        params_lap_data = {
                    "session_key": self.session_id
                }
        query_string = urlencode(params_lap_data)
        URL_lap_data = f"https://api.openf1.org/v1/laps?{query_string}"
        self.lap_data = pd.DataFrame(json.loads(urlopen(URL_lap_data).read().decode('utf-8'))).dropna(subset=['lap_duration'])

    def load_driver_data(self):
        """
            This method loads data related to drivers in the given session.
        """
        self.driver_data = pd.DataFrame(json.loads(urlopen(f'https://api.openf1.org/v1/drivers?session_key={self.session_id}').read().decode('utf-8')))

    def store_race_data(self):
        folder_name = f"data/{self.year}-{self.country_code}-{self.session_name}"
        filename = ("lap_data.json", "driver_data.json")
        os.makedirs(folder_name, exist_ok=True) # Ensure the folder exists so Python doesn't throw a FileNotFoundError

        self.lap_data.to_json(f"{folder_name}/{filename[0]}")
        self.driver_data.to_json(f"{folder_name}/{filename[1]}")


    def ordinal(self, lap_number):
        extension = "th"            
        if (int(str(lap_number)[-1]) == 1) and (lap_number%100 != 11): extension = "st"
        elif (int(str(lap_number)[-1]) == 2) and (lap_number%100 != 12): extension = "nd"
        elif (int(str(lap_number)[-1]) == 3) and (lap_number%100 != 13): extension = "rd"

        return f"{lap_number}{extension}"



    def init_session_data(self):
            """
                Does all the data processesing by putting all the method functions in the right sequence.
                Returns:
                    None
            """
            data_path = (
                Path(f"./data/{self.year}-{self.country_code}-{self.session_name}/lap_data.json"),
                Path(f"./data/{self.year}-{self.country_code}-{self.session_name}/driver_data.json")
            )

            if not (data_path[0].is_file() and data_path[1].is_file()):
                self.load_session_id()
                self.load_lap_data()
                self.load_driver_data()
                self.store_race_data()

            else:
                self.lap_data = pd.read_json(data_path[0])
                self.driver_data = pd.read_json(data_path[1])

    def race_highlights(self, laps=True):
        session = self
        if laps:
            unq_driver_numbs = session.lap_data['driver_number'].unique()
            fastest_driver = session.lap_data[session.lap_data['lap_duration'] == session.lap_data['lap_duration'].min()]
            fastest_driver_num = fastest_driver['driver_number'].to_list()[0]
            fastest_driver_name = session.driver_data[session.driver_data['driver_number'] == fastest_driver_num]['full_name'].to_list()[0]
            lap_number = fastest_driver['lap_number'].to_list()[0]
            duration = fastest_driver['lap_duration'].to_list()[0]

            for i in unq_driver_numbs:
                driver = session.lap_data[(session.lap_data['driver_number'] == i)]
                full_name = session.driver_data[session.driver_data['driver_number'] == i]['full_name'].to_list()[0]
                team_name = session.driver_data[session.driver_data['driver_number'] == i]['team_name'].to_list()[0]
                fastest_lap = (
                    driver[driver['lap_duration'] == driver['lap_duration'].min()]['lap_duration'].to_list()[0], 
                    driver[driver['lap_duration'] == driver['lap_duration'].min()]['lap_number'].to_list()[0]
                )
                avg_lap = driver['lap_duration'].mean()

                print(f'Driver: {full_name} ({team_name})')
                print(f'Fastest lap time is {fastest_lap[0]:.3f}s in lap number {fastest_lap[1]}')
                print(f'Average lap time is {avg_lap:.3f} sec')
                print()



            print(f"\nFastest lap of the entire session was achieved by {fastest_driver_name} in {self.ordinal(lap_number)} lap in just {duration} seconds. ")

    

if __name__ == '__main__':
    session = LapTimeAnalysis(2026, "UAE", "Race")
    session.init_session_data()
    session.race_highlights()
