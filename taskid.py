#!/usr/bin/env python3
# Task ID: TaskID-YYYYMMDDTHHMMSS-xx |
from datetime import datetime, timezone
import os, random, string, argparse

p = argparse.ArgumentParser()
p.add_argument("--utc", action="store_true", help="Use UTC instead of local time")
p.add_argument("--rand", type=int, default=2, help="Random tail length (0+)")
p.add_argument("--prefix", default="TaskID", help="Prefix before ID")
p.add_argument("--title-sep", default=" | Title: ", help="Separator before the task title")
args = p.parse_args()

now = datetime.now(timezone.utc if args.utc else None)
ts = now.strftime("%Y%m%dT%H%M%S")
alphabet = string.ascii_lowercase + string.digits
tail = "".join(random.SystemRandom().choice(alphabet) for _ in range(max(0,args.rand)))
id_str = f"{args.prefix}-{ts}{('-' + tail) if tail else ''}{args.title_sep}"
print(id_str, end="")

