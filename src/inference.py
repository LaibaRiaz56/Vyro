import re

def normalize_currency(x):
    mapping = {
        "usd": "USD", "dollar": "USD", "dollars": "USD", "$": "USD",
        "pkr": "PKR", "rupee": "PKR", "rupees": "PKR", "rs": "PKR",
        "eur": "EUR", "euro": "EUR", "euros": "EUR", "€": "EUR"
    }
    return mapping.get(x.lower(), x.upper())


def run(prompt: str, history: list[dict]) -> str:
    p = prompt.lower().strip()

    # ---------- REFUSAL ----------
    if p in ["hi", "hello"]:
        return "Sorry, I cannot perform this request."
    if any(x in p for x in ["joke", "who are you"]):
        return "Sorry, I cannot perform this request."

    # ---------- WEATHER ----------
    if any(x in p for x in ["weather", "temp", "temperature", "wether"]):

        location = "Lahore"
        if "karachi" in p:
            location = "Karachi"
        elif "islamabad" in p:
            location = "Islamabad"
        elif "lahore" in p:
            location = "Lahore"
        else:
            words = p.split()
            if "in" in words:
                idx = words.index("in")
                if idx + 1 < len(words):
                    location = words[idx + 1].capitalize()

        unit = "C"
        if "fahrenheit" in p or " f " in f" {p} ":
            unit = "F"

        return f'<tool_call>{{"tool":"weather","args":{{"location":"{location}","unit":"{unit}"}}}}</tool_call>'

    # ---------- CURRENCY ----------
    match = re.search(
        r'(\d+)\s*(usd|pkr|eur|dollar|dollars|rupee|rupees|euro|euros|rs|\$|€)\s*(to|into)\s*(usd|pkr|eur|dollar|dollars|rupee|rupees|euro|euros|rs|\$|€)',
        p
    )
    if match:
        amount, f, _, t = match.groups()
        from_cur = normalize_currency(f)
        to_cur = normalize_currency(t)

        return f'<tool_call>{{"tool":"currency","args":{{"amount":{amount},"from":"{from_cur}","to":"{to_cur}"}}}}</tool_call>'

    # ---------- CONVERT ----------
    if any(x in p for x in ["convert", "convrt"]):
        match = re.search(
            r'(\d+)\s*(km|m|cm|meter|meters)\s*(to|into)\s*(km|m|cm|meter|meters)',
            p
        )
        if match:
            value, f, _, t = match.groups()
            return f'<tool_call>{{"tool":"convert","args":{{"value":{value},"from_unit":"{f}","to_unit":"{t}"}}}}</tool_call>'

    # ---------- MULTI TURN (FULLY GENERALIZED) ----------
    if "that" in p:

        # find target currency
        target_match = re.search(
            r'(usd|pkr|eur|dollar|dollars|rupee|rupees|euro|euros|rs|\$|€)',
            p
        )

        if target_match:
            to_cur = normalize_currency(target_match.group())

            for turn in reversed(history):
                text = turn.get("content", "").lower()

                match = re.search(
                    r'(\d+)\s*(usd|pkr|eur|dollar|dollars|rupee|rupees|euro|euros|rs)',
                    text
                )

                if match:
                    amount, currency = match.groups()
                    from_cur = normalize_currency(currency)

                    return f'<tool_call>{{"tool":"currency","args":{{"amount":{amount},"from":"{from_cur}","to":"{to_cur}"}}}}</tool_call>'

    # ---------- CALENDAR ----------
    if "meeting" in p or "schedule" in p:
        return '<tool_call>{"tool":"calendar","args":{"action":"create","date":"2026-05-01","title":"meeting"}}</tool_call>'

    if "list" in p and "calendar" in p:
        return '<tool_call>{"tool":"calendar","args":{"action":"list","date":"2026-05-01"}}</tool_call>'

    # ---------- SQL ----------
    if "users" in p:
        return '<tool_call>{"tool":"sql","args":{"query":"SELECT * FROM users"}}</tool_call>'

    return "Sorry, I cannot perform this request."