# ミッション001：グリスシティ住民名簿システム（初級バージョン）

# 空の住民リストを用意
residents = []

# 住民情報の登録関数
def register_resident():
    name = input("住民の名前を入力してください: ")
    species = input("種族を入力してください: ")
    role = input("役職を入力してください: ")
    resident = {"名前": name, "種族": species, "役職": role}
    residents.append(resident)
    print(f"{name}さんを登録しました！\n")

# 住民一覧の表示関数
def show_residents():
    if not residents:
        print("まだ住民は登録されていません。\n")
        return
    print("\n--- 登録されている住民一覧 ---")
    for r in residents:
        print(f"名前: {r['名前']} / 種族: {r['種族']} / 役職: {r['役職']}")
    print()

# 名前で住民を検索する関数
def search_resident():
    keyword = input("検索する名前を入力してください（部分一致OK）: ")
    found = False
    for r in residents:
        if keyword in r['名前']:
            print(f"名前: {r['名前']} / 種族: {r['種族']} / 役職: {r['役職']}")
            found = True
    if not found:
        print("該当する住民は見つかりませんでした。\n")
    print()

# メインメニューの表示
def main_menu():
    while True:
        print("\n=== グリスシティ住民名簿システム ===")
        print("1. 住民を登録する")
        print("2. 住民一覧を表示する")
        print("3. 名前で住民を検索する")
        print("4. 終了する")
        choice = input("番号を選んでください: ")

        if choice == "1":
            register_resident()
        elif choice == "2":
            show_residents()
        elif choice == "3":
            search_resident()
        elif choice == "4":
            print("システムを終了します。ありがとうございました！")
            break
        else:
            print("無効な選択です。もう一度入力してください。\n")

# メイン処理を開始
main_menu()
