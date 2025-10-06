import random
import time

class SnowmanTeacher:
    def __init__(self, name):
        self.name = name

    def serve_soup(self, children):
        print(f"{self.name}「さぁ、今日はどんなスープが飲みたいかな？」")
        for child in children.names:
            request = random.choice(["コーンスープ", "かぼちゃスープ", "クラムチャウダー"])
            print(f"{child}「{request}がいい！」")
            print(f"{self.name} が {request} を作って {child} に渡した🍲")

    def snow_fight(self, children):
        print("⛄❄️ 雪合戦が始まった！")
        winner = random.choice(children.names)
        print(f"{winner} が勝った！ 雪だるま先生はわざと負けたみたい(*´ω｀*)")

    def snow_art(self, children):
        sculpture = random.choice(["雪うさぎ", "雪リス", "小さな雪だるま"])
        print(f"みんなで {sculpture} を作った！ {self.name}「これは名作じゃ！」")

    def dance_time(self, children):
        print("🎶 みんなで歌とダンス！ゲレンデがステージになった！")

    def star_gazing(self, children):
        print("🌌 夜空に星がきらめいている…")
        for child in children.names:
            print(f"{child}「お星さま、今日もありがとう！」")
        print(f"{self.name}「うむ、心があったかくなるのぅ」")

class Children:
    def __init__(self, names):
        self.names = names

# イベント選択
def random_event(teacher, kids):
    events = [
        teacher.serve_soup,
        teacher.snow_fight,
        teacher.snow_art,
        teacher.dance_time,
        teacher.star_gazing
    ]
    event = random.choice(events)
    event(kids)

# 実行例
teacher = SnowmanTeacher("雪だるま先生")
kids = Children(["たろう", "みき", "けんじ", "さくら"])

print("=== 今日の特別イベント ===")
random_event(teacher, kids)
