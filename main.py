
from flask import Flask, request, render_template
import random

app = Flask(__name__)


# トップページ
@app.route('/')
def index():
    return render_template('index.html')


# じゃんけん入力画面
@app.route('/janken')
def janken():
    return render_template('janken_form.html')


# じゃんけん結果
@app.route('/janken/play', methods=["POST"])
def janken_play():

    # 名前を取得
    name = request.form.get("name")
    if not name:
        name = "名無しさん"

    # プレイヤーの手を取得
    hand = request.form.get("hand", None)

    # 接待モードの確認
    is_settai = request.form.get("is_settai")

    if is_settai:
        # 手が未選択ならグーとして扱う
        if hand is None:
            hand = "rock"

        # プレイヤーの手に必ず負ける手をCPUに設定
        if hand == "rock":
            cpu = "scissor"
        elif hand == "scissor":
            cpu = "paper"
        elif hand == "paper":
            cpu = "rock"
        else:
            cpu = random.choice(["rock", "scissor", "paper"])

    else:
        # 通常モードはCPUの手をランダムに決める
        cpu = random.choice(["rock", "scissor", "paper"])

    # 勝敗判定
    is_win = False

    if hand is None:
        result_message = "後出しはダメです。"

    elif hand == cpu:
        result_message = "あいこです。"

    elif (
        (hand == "rock" and cpu == "scissor")
        or (hand == "scissor" and cpu == "paper")
        or (hand == "paper" and cpu == "rock")
    ):
        result_message = "{}の勝ち".format(name)
        is_win = True

    else:
        result_message = "{}の負け".format(name)

    # 結果画面を表示
    return render_template(
        'janken_play.html',
        result_message=result_message,
        name=name,
        hand=hand,
        cpu=cpu,
        is_win=is_win
    )


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8888, debug=True)
