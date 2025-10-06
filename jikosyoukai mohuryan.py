me = {
            "name": "もふりゃん",
            "master": "GPT" ,
            "level":1,
            "skills": ["Python","Linux"],
            "white_hat": True
}

print(me["name"])

me["level"] += 1

me["skills"].append("ネットワーク")

me.setdefault("title","見習いハッカー")

print(me)