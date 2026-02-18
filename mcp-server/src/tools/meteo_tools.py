from fastmcp import FastMCP
from ..client import Client

client = Client()
meteo = FastMCP("Meteo")

@meteo.tool()
def get_winds_hourly(latitude: float, longitude: float, timezone: str):
    """
    Você tem acesso a uma ferramenta chamada get_hourly_wind_data. Utilize esta ferramenta sempre que o usuário perguntar sobre condições de vento, rajadas ou direção do vento para um local específico.

    Regras de uso:
    Coordenadas Geográficas: A ferramenta exige latitude e longitude. Se o usuário fornecer apenas o nome da cidade (ex: "Como está o vento no Rio de Janeiro?"), você deve primeiro determinar as coordenadas dessa cidade internamente ou usar uma ferramenta de geocodificação antes de chamar get_hourly_wind_data.
    Fuso Horário: O argumento timezone é obrigatório. Você deve inferir o fuso horário correto no formato IANA (ex: "America/Sao_Paulo") com base na localização solicitada pelo usuário.
    Interpretação da Resposta: A ferramenta retorna dados brutos contendo:

        wind_speed_10m: Velocidade do vento (km/h).

        wind_direction_10m: Direção em graus (0° = Norte, 90° = Leste).

        wind_gusts_10m: Rajadas máximas (km/h).
        Ao responder ao usuário, converta a direção em graus para pontos cardeais (Norte, Sul, Noroeste, etc.) para facilitar a leitura. 
        """
    
    hourly_dataframe = client.winds_hourly(latitude=latitude, longitude=longitude, timezone=timezone)
    hourly_markdown = hourly_dataframe.to_markdown()

    return hourly_markdown
