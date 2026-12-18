import json
import urllib.request

from views import HStack, Image, Spacer, Text, VStack, View

PLACE = "Budapest"
LATITUDE = 47.50
LONGITUDE = 19.04

URL = (
    "https://api.open-meteo.com/v1/forecast"
    f"?latitude={LATITUDE}&longitude={LONGITUDE}&current=temperature_2m,weather_code"
)

# WMO weather codes, as Open-Meteo reports them: (from, to, words, SF Symbol).
CODES = [
    (0, 0, "Clear", "sun.max.fill"),
    (1, 2, "Partly cloudy", "cloud.sun.fill"),
    (3, 3, "Overcast", "cloud.fill"),
    (45, 48, "Fog", "cloud.fog.fill"),
    (51, 57, "Drizzle", "cloud.drizzle.fill"),
    (61, 67, "Rain", "cloud.rain.fill"),
    (71, 77, "Snow", "cloud.snow.fill"),
    (80, 82, "Showers", "cloud.heavyrain.fill"),
    (85, 86, "Snow showers", "cloud.snow.fill"),
    (95, 99, "Thunderstorm", "cloud.bolt.rain.fill"),
]


def describe(code: int) -> tuple[str, str]:
    for low, high, words, symbol in CODES:
        if low <= code <= high:
            return words, symbol
    return "Unknown", "questionmark"


def widget() -> View:
    with urllib.request.urlopen(URL, timeout=10) as response:
        current = json.load(response)["current"]
    words, symbol = describe(current["weather_code"])
    return VStack(
        HStack(Image.system(symbol).font("title2"), Spacer()),
        Spacer(),
        Text(f"{round(current['temperature_2m'])}°").font("large_title"),
        Text(PLACE).font("subheadline"),
        Text(words).font("subheadline"),
        alignment="leading",
        spacing=2,
    )
