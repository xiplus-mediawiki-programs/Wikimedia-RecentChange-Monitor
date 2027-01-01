# -*- coding: utf-8 -*-
import argparse
import json
import logging
import multiprocessing
import os
import time
import traceback
from datetime import datetime, timezone

from sseclient import SSEClient as EventSource

import rc
from Monitor import Monitor, MonitorLogHandler
from rc import process

parser = argparse.ArgumentParser()
parser.add_argument('--sleep', type=int, default=60)
parser.add_argument('--timeout', type=int, default=900)
parser.add_argument('-d', '--debug', action='store_const', dest='loglevel', const=logging.DEBUG)
parser.add_argument('-v', '--verbose', action='store_const', dest='loglevel', const=logging.INFO)
parser.set_defaults(loglevel=logging.WARNING)
args = parser.parse_args()
print(args)

logging.basicConfig(level=args.loglevel,
                    format='%(asctime)s [%(filename)20s:%(lineno)4s] %(levelname)7s %(message)s')

M = Monitor()

logging.getLogger().addHandler(MonitorLogHandler(M, 'allwiki'))

os.environ['TZ'] = 'UTC'

URL = 'https://stream.wikimedia.org/v2/stream/recentchange'

headers = {
    'User-Agent': M.wp_user_agent,
}


def main(lastOffset):
    # Open fresh connections in the child. Otherwise a terminated child can leave
    # an uncommitted transaction on the socket inherited from the parent, which
    # stays open and holds its locks forever.
    M.db_connect()
    rc.M.db_connect()

    fullUrl = URL
    if lastOffset.value > 0:
        fullUrl += '?since={}'.format(datetime.fromtimestamp(lastOffset.value, tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
    for event in EventSource(fullUrl, headers=headers):
        if event.event == 'message':
            if len(event.data) == 0:
                continue

            logging.debug(event.data)

            try:
                change = json.loads(event.data)
            except json.decoder.JSONDecodeError as e:
                msg = 'UnicodeDecodeError: {}. {}'.format(e, event.data)
                logging.error(msg)
                continue
            process(change)
            if 'timestamp' in change:
                lastOffset.value = int(change['timestamp'])


# Do not use a lock: if the child is terminated while holding it, the lock is never
# released and the main loop deadlocks. Only the child writes this aligned int, so
# plain reads and writes are safe.
lastOffset = multiprocessing.Value('i', 0, lock=False)
while True:
    try:
        print('Last-Event-ID', lastOffset.value)
        p = multiprocessing.Process(target=main, args=(lastOffset,))
        p.start()
        p.join(timeout=args.timeout)

        if p.is_alive():
            p.terminate()
            p.join()

    except Exception as e:
        traceback.print_exc()
        M.error(traceback.format_exc(), noRaise=True)

        time.sleep(args.sleep)
