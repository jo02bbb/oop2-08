
from flask import Flask, request, render_template
import random

app = Flask(__name__)


# 1. トップ画面
@app.route('/')
def index():
    return render_template('index.html')


# 2. じゃんけんの入力画面
@app.route('/janken')
def janken():
    return render_template('janken_form.html')


# 3. じゃんけんの結果画面
@app.route('/janken/play', methods=["POST"])
def janken_play():
    name = request.form.get("name")
    hand = request.form.get("hand")

    if not name:
        name = "名無しさん"

    cpu = random.choice(["rock", "scissor", "paper"])

    if hand == "rock":
        if cpu == "scissor":
            result_message = "{}の勝ち".format(name)
        elif cpu == "paper":
            result_message = "{}の負け".format(name)
        else:
            result_message = "引き分け"

    elif hand == "scissor":
        if cpu == "paper":
            result_message = "{}の勝ち".format(name)
        elif cpu == "rock":
            result_message = "{}の負け".format(name)
        else:
            result_message = "引き分け"

    elif hand == "paper":
        if cpu == "rock":
            result_message = "{}の勝ち".format(name)
        elif cpu == "scissor":
            result_message = "{}の負け".format(name)
        else:
            result_message = "引き分け"

    else:
        result_message = "後出しはダメです。"

    return render_template(
        'janken_play.html',
        result_message=result_message,
        name=name,
        hand=hand,
        cpu=cpu
    )


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8888, debug=True)
