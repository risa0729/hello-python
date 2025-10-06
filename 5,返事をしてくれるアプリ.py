#ユーザーがメッセージを入力してボタンを押すと返事を返してくれるアプリ

import tkinter as tk

def show_message():
    message = name_entry.get()
    message = message_entry.get()
    result_label.config(text= f"{name}さんが「{message}」と話しました」")

#ウインドウの基本設定

root = tk.Tk()
root.title("おしゃべりアプリ")  #ウィンドウのタイトル
root.geometry("400x300")    #ウィンドウのサイズ

#名前の入力欄
tk.label(root,text="名前").pack()
name_entry = tk.Entry(root)
name_entry.pack()

#ボタン
submit_

#ウインドウを表示しつづける
root.mainloop()
