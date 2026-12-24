import os
line = "Ho ho \u2014 sorry, kid: the elves labeled every box 'definitely not socks,' and frankly, at 3 a.m. over Ohio, I believed them."
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt","w",encoding="utf-8").write(line+"\n")
