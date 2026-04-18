import json
import random

weather = [
    "weather in karachi",
    "tell me temperature in lahore",
    "wether in islamabad",
    "temp in karachi",
    "temperature in lahore"
]

currency = [
    "100 usd to pkr",
    "convert 200 dollars into rupees",
    "50 eur to usd",
    "75 euros into pkr",
    "100 dollars to eur"
]

convert = [
    "convert 5 km to m",
    "10 meters to cm",
    "3 km into m",
    "200 cm to m",
    "7 m to cm"
]

calendar = [
    "schedule meeting",
    "create meeting",
    "list calendar",
    "show calendar",
]

sql = [
    "users table",
    "show users",
    "get all users",
]

data = []

for p in weather:
    loc = "Karachi" if "karachi" in p else "Lahore" if "lahore" in p else "Islamabad"
    data.append({
        "prompt": p,
        "output": f'<tool_call>{{"tool":"weather","args":{{"location":"{loc}","unit":"C"}}}}</tool_call>'
    })

for p in currency:
    data.append({
        "prompt": p,
        "output": '<tool_call>{"tool":"currency","args":{"amount":100,"from":"USD","to":"PKR"}}</tool_call>'
    })

for p in convert:
    data.append({
        "prompt": p,
        "output": '<tool_call>{"tool":"convert","args":{"value":5,"from_unit":"km","to_unit":"m"}}</tool_call>'
    })

for p in calendar:
    if "list" in p or "show" in p:
        data.append({
            "prompt": p,
            "output": '<tool_call>{"tool":"calendar","args":{"action":"list","date":"2026-05-01"}}</tool_call>'
        })
    else:
        data.append({
            "prompt": p,
            "output": '<tool_call>{"tool":"calendar","args":{"action":"create","date":"2026-05-01","title":"meeting"}}</tool_call>'
        })

for p in sql:
    data.append({
        "prompt": p,
        "output": '<tool_call>{"tool":"sql","args":{"query":"SELECT * FROM users"}}</tool_call>'
    })

with open("training_data.jsonl", "w") as f:
    for d in data:
        f.write(json.dumps(d) + "\n")

print("Safe synthetic dataset generated ")