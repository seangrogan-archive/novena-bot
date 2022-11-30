import datetime
import json
import os
import time
import pickle

import schedule
import telegram
from tqdm import tqdm


def novena_bot_cycle():
    last = read_pickle("./pars/last_run_TEST.pkl")
    if last is not None:
        if (datetime.datetime.now() - last).seconds > 1:
            print("Running Short!")
            scrub_chat()
            send_novena()
    print(f"Scheduling Novena {datetime.datetime.now()}")
    schedule.every(30).seconds.do(scrub_chat)
    schedule.every(30).seconds.do(send_novena)
    print(f"Running Novena {datetime.datetime.now()}")
    while True:
        schedule.run_pending()
        time.sleep(1)


def scrub_chat(bot_api="./pars/novena_bot_api.json"):
    _api = read_json(bot_api)
    bot = telegram.Bot(_api['api_key'])
    i = -1
    found = False
    done = False
    print("Scrubbing...")
    print(f"done")


def send_novena(
        novena_file="./novenas/saint-rita-novena.json",
        day_file="./pars/novena_day_TEST.json",
        bot_api="./pars/novena_bot_api.json",
        last_run_data="./pars/last_run_TEST.pkl",
        override_day=None
):
    _novena = read_json(novena_file)
    _day = read_json(day_file)
    _api = read_json(bot_api)
    novena_to_send = _novena[str(_day[0] + 1)]
    if override_day:
        novena_to_send = _novena[override_day]
        _day[0] = override_day - 1
    print(f"Day {str(_day[0] + 1)} of Saint Rita's Novena")
    print(novena_to_send)
    # bot = telegram.Bot(_api['api_key'])
    # bot.sendMessage(
    #     chat_id=_api["chat_target"],
    #     text=f"Day {str(_day[0] + 1)} of Saint Rita's Novena",
    # )
    # bot.sendMessage(
    #     chat_id=_api["chat_target"],
    #     text=novena_to_send,
    # )
    _day[0] = (1 + _day[0]) % 9
    write_json(day_file, _day)
    write_pickle(last_run_data, datetime.datetime.now())
    return _day[0]


def read_json(file):
    with open(file) as f:
        data = json.load(f)
    return data


def write_json(file, data):
    with open(file, 'w') as f:
        json.dump(data, f, indent=4)
    return data


def write_pickle(filename, data):
    print(f"Dumping Picklefile {filename}")
    automkdir(filename)
    pickle.dump(data, open(filename, "wb"))


def read_pickle(pickle_file_to_try_to_load):
    print(f"Trying to load pickle file {pickle_file_to_try_to_load}")
    try:
        data = pickle.load(open(pickle_file_to_try_to_load, "rb"))
        print(f" Loaded file {pickle_file_to_try_to_load}")
        return data
    except:
        print(f" Failed to load file {pickle_file_to_try_to_load}")
        return None


def automkdir(filename):
    os.makedirs(os.path.dirname(filename), exist_ok=True)


if __name__ == '__main__':
    novena_bot_cycle()
