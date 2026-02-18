from src.tools.meteo_tools import meteo

if __name__ == "__main__":
    meteo.run(transport="http", host="127.0.0.1", port=8000)