from urllib.request import urlopen
import json
import pandas as pd
import numpy as np


class lap_time_analysis:
    def __init__(self, year:int, country_code:str, session_name:str): 
        self.session_id = None
        self.lap_data = None
        self.driver_data = None

        self.year = year
        self.country_code = country_code
        self.session_name = session_name

    def load_session_id(self):
        params_session_id = {
            "year": self.year,
            "country_code": self.country_code,
            "session_name": self.session_name
        }
        URL_session_id = f"https://api.openf1.org/v1/sessions?year={params_session_id['year']}&country_code={params_session_id['country_code']}&session_name={params_session_id['session_name']}"

        self.session_id = json.loads(urlopen(URL_session_id).read().decode('utf-8'))[0]['session_key']  

    def load_lap_data(self):
        params_lap_data = {
                    "session_key": self.session_id
                }
        URL_lap_data = f"https://api.openf1.org/v1/laps?session_key={params_lap_data['session_key']}"
        self.lap_data = pd.DataFrame(json.loads(urlopen(URL_lap_data).read().decode('utf-8')))

    def load_driver_data(self):
        self.driver_data = pd.DataFrame(json.loads(urlopen(f'https://api.openf1.org/v1/drivers?session_key={self.session_id}').read().decode('utf-8')))

    def driver_name_mapping(self):
        driver_name_mapping = {}

        for i in self.lap_data['driver_number'].unique():
            driver_name_mapping[int(i)] = self.driver_data[self.driver_data['driver_number'] == int(i)]['full_name']

        self.driver_data = driver_name_mapping

    def drive_lap_time_mapping(self):
        self.lap_data['lap_duration'][0]
        driver_timing_mapping = {}

        for i in range(len(self.lap_data['lap_number'])):
            if int(self.lap_data['driver_number'][i]) in driver_timing_mapping:
                driver_timing_mapping[int(self.lap_data['driver_number'][i])].append(float(self.lap_data['lap_duration'][i]))

            else:
                driver_timing_mapping[int(self.lap_data['driver_number'][i])] = [float(self.lap_data['lap_duration'][i])]

        self.lap_data = driver_timing_mapping

    def init_session_data(self):
        self.load_session_id()
        self.load_lap_data()
        self.load_driver_data()
        self.driver_name_mapping()
        self.drive_lap_time_mapping()

    def get_driver_name(self, driver_number):
        return (' '.join(self.driver_data[driver_number].to_string().split(' ')[-2:]))

    def race_highlights(self, laps=True):
        if laps:
            fastest_driver = None
            fastest_time = None
            lap_number = None
            extension = "th"

            for i in self.lap_data:
                print(f"Driver Name: {self.get_driver_name(i)}")
                print(f"Fastest Lap Time was {min(self.lap_data[i])}s in the lap number {self.lap_data[i].index(min(self.lap_data[i]))+1}")
                print(f"Avg lap time for {self.get_driver_name(i)} was {float(np.array(self.lap_data[i]).mean())}s")
                print()

                if (fastest_time is None) or (fastest_time > min(self.lap_data[i])):
                    fastest_time = min(self.lap_data[i])
                    fastest_driver = self.get_driver_name(i)
                    lap_number = self.lap_data[i].index(min(self.lap_data[i]))+1

            if (int(str(lap_number)[-1]) == 1) and int(str(lap_number)[-2]) != 1: extension = "st"
            elif (int(str(lap_number)[-1]) == 2) and (int(str(lap_number)[-2]) != 1): extension = "nd"
            elif (int(str(lap_number)[-1]) == 3) and (int(str(lap_number)[-2]) != 1): extension = "rd"

            print(f"Fastest Lap in the entire race was made by {fastest_driver} in {fastest_time}s on his {lap_number}{extension} lap.")

    

if __name__ == '__main__':
    session = lap_time_analysis(2026, "UAE", "Race")
    session.init_session_data()
    session.race_highlights()

