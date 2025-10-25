import typing
from utils import fetch_weather
from config import logger

def get_weather(city_name: str) -> typing.Dict[str, typing.Any]:

    logger.info(f"processing weather request for city: {city_name}")

    if not city_name or not city_name.strip():
        logger.warning("recieved empty/invalid city name")
        return {"response": "failed", "error": "invalid city name"}
    
    try:
        result = fetch_weather(city_name.strip())
    
    except Exception as e: #this will catch unexpected internal errors, this is just some basic error handling... improve this
        logger.critical(f"unexpected error when fetching weather: {e}")
        return {"response": "failed", "error": "internal_error", "details": str(e)}
    
    return result

"""# Optional direct test entry point
if __name__ == "__main__":
    city = input("Enter city name: ")
    data = get_weather(city)
    print(data)"""