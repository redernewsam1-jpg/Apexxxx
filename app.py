import os
import sys
import atexit
import subprocess
from flask import Flask

app = Flask(__name__)

if os.environ.get("BOT_STARTED") != "1":
    env = os.environ.copy()
    env["BOT_STARTED"] = "1"
    bot_proc = subprocess.Popen([sys.executable, "main.py"], env=env)
    atexit.register(bot_proc.terminate)


@app.route("/")
def health():
    return "Bot running", 200
