import json

import schedule
import time
import telegram.ext
import telegram

# schedule.every().day.at("10:30").do(send_noveana)


def get_user_pref(username):
    try:
        with open(f"./users/user-preferences-{username}.json") as f:
            user_prefs = json.load(f)
    except:
        user_prefs = {"username": "seangrogan",
                      "novenas-in-progress": [None],
                      "message-time": [None],
                      "noveana-day": [1]}
    return user_prefs


def update_user_pref(prefs, username):
    with open(f"./users/user-preferences-{username}.json") as f:
        user_prefs = json.dump(prefs, f, indent=4)


def start(update, context) -> str:
    """Send a message when the command /start is issued."""
    user = update.effective_user
    update.message.reply_markdown_v2(
        fr'Hi {user.mention_markdown_v2()}\!'
        # reply_markup=ForceReply(selective=True),
    )
    return user


def run_novena_bot():
    updater = telegram.ext.Updater("5683312074:AAEL1hLxWMzOpvYDeli09eW5zRElV1oZc4I")
    dispatcher = updater.dispatcher
    username = dispatcher.add_handler(telegram.ext.CommandHandler("start", start))
    updater.start_polling()
    updater.idle()
    print(username)
