import random
import time

class SnowmanTeacher:
    def __init__(self, name):
        self.name = name
        self.energy = 100

    def greet_children(self):
        print(f"{self.name}「おはよう！今日はいっぱい遊んで、いっぱい笑おうね！」")

    def make_slide(self, design):
        print(f"{self.name} が {design} 型の雪の滑り台を作った！")

    def hide_treats(self):
        hiding_spots = ["雪の帽子", "リスのしっぽ", "かまくらの入り口"]
        spot = random.choice(hiding_spots)
        print(f"{self.name} はこっそりお菓子を {spot} に隠した！")
        return spot

    def give_candy(self, child):
        print(f"{self.name}「{child}くん、よくがんばったね！苺雪キャンディーをどうぞ！」")

    def bedtime_story(self):
        print(f"{self.name}「今日もみんなと遊べて幸せじゃ。吹雪の夜も、わしらは一緒じゃぞ。」")

class Children:
    def __init__(self, names):
        self.names = names

    def play_slide(self, design):
        for child in self.names:
            print(f"{child} が {design} 滑り台をシューッと滑った！")

    def search_treats(self, spot):
        finder = random.choice(self.names)
        print(f"{finder} が一番に {spot} でお菓子を見つけた！")

# シミュレーション開始
teacher = SnowmanTeacher("雪だるま先生")
kids = Children(["たろう", "みき", "けんじ", "さくら"])

# 朝のあいさつ
teacher.greet_children()
time.sleep(1)

# 滑り台イベント
teacher.make_slide("雪だるま")
kids.play_slide("雪だるま")

time.sleep(1)

teacher.make_slide("リス")
kids.play_slide("リス")

# 宝探しイベント
spot = teacher.hide_treats()
kids.search_treats(spot)

# ごほうび
teacher.give_candy("さくら")

time.sleep(1)

# 夜のお話
teacher.bedtime_story()
