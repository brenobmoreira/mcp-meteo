from typing import Any
import requests_cache
from retry_requests import retry
import openmeteo_requests
import pandas as pd

class Client():
    def __init__(self):
        self.cache_session = requests_cache.CachedSession('.cache', expire_after=3600)
        self.retry_session = retry(self.cache_session, retries=5, backoff_factor=0.2)
        self.open_meteo = openmeteo_requests.Client(session=self.retry_session)

        self.url = "https://api.open-meteo.com/v1/forecast"

    def winds_hourly(self, latitude: float, longitude: float, timezone: str) -> pd.DataFrame:
        params = {
            "latitude": latitude,
            "longitude": longitude,
            "hourly": ["wind_direction_10m", "wind_speed_10m", "wind_gusts_10m"],
            "timezone": timezone,
        }

        responses = self.open_meteo.weather_api(self.url, params=params)
        response = responses[0]
        hourly = response.Hourly()

        hourly_wind_direction_10m = hourly.Variables(0).ValuesAsNumpy()
        hourly_wind_speed_10m = hourly.Variables(1).ValuesAsNumpy()
        hourly_wind_gusts_10m = hourly.Variables(2).ValuesAsNumpy()

        hourly_data = {"date": pd.date_range(
            start = pd.to_datetime(hourly.Time(), unit = "s", utc = True),
            end =  pd.to_datetime(hourly.TimeEnd(), unit = "s", utc = True),
            freq = pd.Timedelta(seconds = hourly.Interval()),
            inclusive = "left"
        )}

        hourly_data["wind_direction_10m"] = hourly_wind_direction_10m
        hourly_data["wind_speed_10m"] = hourly_wind_speed_10m
        hourly_data["wind_gusts_10m"] = hourly_wind_gusts_10m

        hourly_dataframe = pd.DataFrame(data = hourly_data)

        return hourly_dataframe
        
        


