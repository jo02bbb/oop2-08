
from flask import Flask, request, render_template
from datetime import datetime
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

    # 接待モード
    if is_settai:
        if hand is None:
            hand = "rock"

        if hand == "rock":
            cpu = "scissor"
        elif hand == "scissor":
            cpu = "paper"
        elif hand == "paper":
            cpu = "rock"
        else:
            cpu = random.choice(["rock", "scissor", "paper"])
    else:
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

    return render_template(
        'janken_play.html',
        result_message=result_message,
        name=name,
        hand=hand,
        cpu=cpu,
        is_win=is_win
    )


# 占い入力画面
@app.route('/uranai')
def uranai():
    return render_template('uranai_form.html')


# 占い結果
@app.route('/uranai/play', methods=["POST"])
def uranai_play():

    name = request.form.get("name", "").strip()
    birthday = request.form.get("birthday", "")

    messages = {
        5: "最高の一日になります！何事もうまくいくでしょう。",
        4: "良いことがありそうです。積極的に行動しましょう。",
        3: "平穏な一日です。いつも通りのペースを大切に。",
        2: "少し注意が必要な日です。忘れ物に気をつけましょう。",
        1: "今日は無理をせず、ゆっくり休むのが吉です。"
    }

    try:
        if not name or not birthday:
            raise ValueError

        # 生年月日を日付に変換
        birth_date = datetime.strptime(birthday, "%Y-%m-%d")

        # 今日と誕生日をyyyyMMdd形式の整数に変換
        today_int = int(datetime.now().strftime("%Y%m%d"))
        birth_int = int(birth_date.strftime("%Y%m%d"))

        # 日付の差の絶対値
        diff = abs(today_int - birth_int)

        # 占い結果を計算
        results_table = [5, 1, 3, 2, 4]
        index = (diff * len(name)) % 5

        uranai_rank = results_table[index]
        result_message = messages[uranai_rank]

    except (ValueError, TypeError):
        name = name if name else "未入力"
        uranai_rank = 1
        result_message = "入力不備で占えませんでした"

    return render_template(
        'uranai_play.html',
        name=name,
        uranai_rank=uranai_rank,
        result_message=result_message
    )


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8888, debug=True)
