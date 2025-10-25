import requests
import typing
import os
import dotenv
from config import logger


#this is the function that will call the 3rd party API
def fetch_weather(name : str) -> typing.Dict[str, typing.Any]:

    #early check for a missing API key
    try:
        dotenv.load_dotenv()

        appid : str = os.getenv("API_KEY", "") 

    except:
        #appid is defined anyways so later code doesn't crash
        appid = ""

    if not appid:
        logger.critical("error occured: missing API_KEY in environment")
        return {"response": "failed", "error": "missing_api_key"}

    fetch_parameters : typing.Dict[str, str] = {
        "q" : name,
        "appid" : appid,
        "units" : "metric"
    }

    base_url : str = "https://api.openweathermap.org/data/2.5/weather?"

    try:
        response : requests.Response = requests.get(url = base_url, params = fetch_parameters)

    except requests.exceptions.RequestException as e:
        #this will catch any network, DNS, timeout, connection errors, etc.
        logger.error(f"error occured while making the request: {e}")
        return {"response" : "failed", "error": "request_exception", "details": str(e)}

    if response.status_code == 200:

        logger.info("fetching weather data from 3rd party API...")

        try:

            weather_data : typing.Dict[typing.Any, typing.Any] = response.json()

        except ValueError as e: #this will handle any invalid json

            logger.error(f"error occured: invalid JSON response: {e}")
            return {"response" : "failed", "error": "invalid_json", "details": str(e)}

        try:
            response_name : str = weather_data["name"]
            response_temp : int = weather_data["main"]["temp"]
            response_desc : str = weather_data["weather"][0]["description"]

        except (KeyError, IndexError, TypeError) as e:  #for any missing keys or unexpected structure

            logger.error(f"error occured while parsing response JSON: {e}")
            
            logger.info("raw response:", weather_data) #remove before production, only for debugging

            return {"response" : "failed", "error": "malformed_json", "details": str(e)}

        response_result : typing.Dict[str, typing.Any] =  {
            "city name" : response_name,
            "temprature" : response_temp,
            "description" : response_desc
        }

        logger.info(response_result)

        return response_result
    
    else:
        #try to surface a helpful error message from the API if it's JSON, otherwise print text
        try:
            err_json = response.json()
            err_msg = err_json.get("message") or err_json

        except ValueError:

            err_msg = response.text

        logger.error(f"error occured: status_code={response.status_code}, message={err_msg}")
        return {"response" : "failed", "status_code": response.status_code, "error_message": err_msg}
    

