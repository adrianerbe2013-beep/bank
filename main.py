from flask import Flask, render_template,request,redirect,url_for
import random
from datetime import datetime
app = Flask(__name__)


balance = 1000
name = "Адриан"
phone = "+123456789"


history_operation = []

@app.route('/')
def index():
    return render_template(
        'index.html',
        balance=balance,
        name=name,
        phone=phone
    )


@app.route("/deposit", methods=['POST', 'GET'])
def deposit():
    global balance
    if request.method == "POST":
        num = int(request.form['num'])
        if num > 0:
            balance += num
            date = datetime.now()
            history_operation.append(f"{date} +{num}")
            return redirect(url_for("index"))
    return render_template("deposit.html")


@app.route("/withdraw", methods=['POST', 'GET'])
def withdraw():
    global balance
    if request.method == "POST":
        num = int(request.form['num'])
        date = datetime.now()
        history_operation.append(f"{date} -{num}")
        balance -= num
        return redirect(url_for("index"))


    return render_template("withdraw.html")



@app.route("/history", methods=['GET', 'POST'])
def history():
    global history_operation
    return render_template("history.html", history_operation=history_operation)

if __name__ == '__main__':
    app.run(debug=True)