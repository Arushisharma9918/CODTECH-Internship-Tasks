import requests
import matplotlib.pyplot as plt
import seaborn as sns

# Replace with your OpenWeatherMap API key
API_KEY = "190846ad684cc4b244438a3b5938c7f4"
CITY = "Delhi"

url = f"http://api.openweathermap.org/data/2.5/forecast?q={CITY}&appid={API_KEY}&units=metric"

response = requests.get(url)
data = response.json()

dates = []
temps = []

for item in data['list'][:8]:
    dates.append(item['dt_txt'])
    temps.append(item['main']['temp'])

sns.set(style="darkgrid")

plt.figure(figsize=(10,5))
plt.plot(dates, temps, marker='o')

plt.xticks(rotation=45)
plt.xlabel("Date & Time")
plt.ylabel("Temperature (°C)")
plt.title("Weather Forecast - Delhi")

plt.tight_layout()
plt.show()