from flask import Flask, render_template
import random

app = Flask(__name__)


# おみくじアプリルーティング
@app.route("/omikuji")
def omikuji():
    # テンプレートでresult変数を使用する
    result = random.choice(["大吉！！", "吉", "凶"])
    return render_template("omikuji.html", result=result)


if __name__ == "__main__":
    app.run(port=8000, debug=True)
