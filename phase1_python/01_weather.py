# -*- coding: utf-8 -*-
"""里程碑一：调用天气 API，输入城市打印预报（纯 requests，不需要 Key）"""
import sys, io, requests
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

city = input("输入城市（英文，如 changsha）: ").strip() or "changsha"
# wttr.in 是免费天气接口，format=j1 返回 JSON
url = f"https://wttr.in/{city}?format=j1"
r = requests.get(url, timeout=15, headers={"User-Agent": "curl/8.0"})
r.raise_for_status()
data = r.json()

now = data["current_condition"][0]
print(f"\n{city} 当前：{now['temp_C']}°C，湿度 {now['humidity']}%，{now['weatherDesc'][0]['value']}")
print("\n未来三天：")
for day in data["weather"][:3]:
    print(f"  {day['date']}  最高 {day['maxtempC']}°C / 最低 {day['mintempC']}°C")
