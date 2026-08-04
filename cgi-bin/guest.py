#!/usr/bin/env python3
import os,sys
import datetime
import fcntl
from urllib.parse import parse_qs

length = int(os.environ.get('CONTENT_LENGTH', 0))
body = sys.stdin.read(length)
data = parse_qs(body)

name = data.get('name',[''])[0].strip()
site = data.get('site',[''])[0].strip()
comment = data.get('comment',[''])[0].strip()
utc_now = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0)

print("Content-Type: text/html")
print()
print(f'<html><body><h1>Guestbook Entry</h1><p>DateTime = {utc_now}<br> Name = {name}<br> Site = {site}<br> Comment = {comment} </p><p>Thank you for your feedback!</p><p><strong>Your comments may be posted after review.</strong></p><section><p><a href="https://citizenalex.envs.net" title="citizenalex - heart & soul">take me home</a></p></section></body></html>')

with open('/home/citizenalex/public_html/moderation.txt','a', encoding="UTF-8") as f:
    fcntl.flock(f, fcntl.LOCK_EX)
    f.write(f'{utc_now} | {name} | {site} | {comment}\n')
    fcntl.flock(f, fcntl.LOCK_UN)
