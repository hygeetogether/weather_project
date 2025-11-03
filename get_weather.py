# HTTP 요청을 보내기 위한 requests 라이브러리를 가져옵니다.
import requests
# 운영 체제의 환경 변수에 접근하기 위해 os 라이브러리를 가져옵니다.
import os

# --- API 키 설정 (참고용) ---
# 현재 사용하는 Open-Meteo API는 키가 필요 없습니다.
# 만약 OpenWeatherMap 같이 API 키가 필요한 다른 서비스를 사용한다면,
# 아래와 같이 주석을 해제하고 환경 변수에서 API 키를 가져와 사용할 수 있습니다.
#
# API_KEY = os.getenv("WEATHER_API_KEY")
# if not API_KEY:
#     # 환경 변수가 설정되지 않았을 경우 오류 메시지를 출력하고 프로그램을 종료합니다.
#     print("오류: WEATHER_API_KEY 환경 변수가 설정되지 않았습니다.")
#     exit()

def get_current_weather(latitude, longitude):
    """
    Open-Meteo API를 사용하여 특정 위치의 현재 날씨를 가져옵니다.
    
    :param latitude: 조회할 위치의 위도
    :param longitude: 조회할 위치의 경도
    :return: 날씨 정보가 담긴 딕셔너리 또는 실패 시 None
    """
    # 날씨 정보를 요청할 API의 기본 URL 주소입니다.
    base_url = "https://api.open-meteo.com/v1/forecast"
    
    # API에 전달할 파라미터들을 딕셔너리 형태로 정의합니다.
    params = {
        "latitude": latitude,          # 조회할 위치의 위도
        "longitude": longitude,        # 조회할 위치의 경도
        "current_weather": True,       # 'current_weather' 객체에 현재 날씨 정보를 요청합니다.
        "timezone": "Asia/Seoul"       # 시간대를 서울 기준으로 설정합니다.
        # API 키가 필요한 경우, 아래처럼 파라미터에 추가할 수 있습니다.
        # "appid": API_KEY
    }

    try:
        # requests 라이브러리를 사용하여 API에 GET 요청을 보냅니다.
        response = requests.get(base_url, params=params)
        # HTTP 응답 코드가 200-299 범위가 아닐 경우, HTTPError 예외를 발생시킵니다.
        response.raise_for_status()
        # 응답받은 JSON 형식의 문자열을 파이썬 딕셔너리로 변환하여 반환합니다.
        return response.json()
    except requests.exceptions.RequestException as e:
        # 네트워크 오류 등 요청 중에 예외가 발생하면 오류 메시지를 출력하고 None을 반환합니다.
        print(f"날씨 정보를 가져오는 중 오류가 발생했습니다: {e}")
        return None

# 이 스크립트가 다른 파일에서 모듈로 import되지 않고, 직접 실행될 때만 아래 코드가 동작하도록 합니다.
if __name__ == "__main__":
    # 날씨를 조회할 익산시의 위도와 경도를 변수에 저장합니다.
    iksan_latitude = 35.94
    iksan_longitude = 126.95

    # get_current_weather 함수를 호출하여 날씨 데이터를 가져옵니다.
    weather_data = get_current_weather(iksan_latitude, iksan_longitude)

    # 날씨 데이터가 성공적으로 받아와졌는지 (None이 아닌지) 확인합니다.
    if weather_data:
        # 받아온 데이터에서 'current_weather' 키에 해당하는 값을 가져옵니다.
        current_weather = weather_data.get("current_weather")
        # 현재 날씨 정보가 있는지 확인합니다.
        if current_weather:
            # 현재 기온 정보를 가져옵니다.
            temperature = current_weather.get("temperature")
            # 현재 풍속 정보를 가져옵니다.
            wind_speed = current_weather.get("windspeed")
            # 현재 날씨 코드 정보를 가져옵니다.
            weather_code = current_weather.get("weathercode")

            # 조회된 날씨 정보를 형식에 맞게 화면에 출력합니다.
            print("익산시 현재 날씨:")
            print(f"  - 기온: {temperature}°C")
            print(f"  - 풍속: {wind_speed} km/h")
            # 날씨 코드는 WMO(세계기상기구)의 표준 코드를 따릅니다.
            # 관련 문서: https://www.nodc.noaa.gov/archive/arc0021/0002199/1.1/data/0-data/HTML/WMO-CODE/WMO4677.HTM
            print(f"  - 날씨 코드: {weather_code}")
        else:
            # 응답 데이터에 현재 날씨 정보가 없을 경우 메시지를 출력합니다.
            print("현재 날씨 정보를 찾을 수 없습니다.")
    else:
        # 날씨 정보를 가져오지 못했을 경우 메시지를 출력합니다.
        print("날씨 정보를 가져오지 못했습니다.")