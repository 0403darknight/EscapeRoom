import random
import pandas as pd
import requests
import numpy as ny

logfile = './conn.log'
sample_percent = .09
num_lines = sum(1 for line in open(logfile))
slines = set(sorted(random.sample(range(num_lines), int(num_lines * sample_percent))))
print (('%s lines in %s, using a sample of %s lines') %(num_lines, logfile, len(slines)))

w = open(outfile, 'w+')
r = open(logfile, 'r+')
linecount = 0
for line in r:
    if linecount in slines:
        w.write(line)
    linecount += 1
w.close()
r.close()

outfile = 'trial.txt'
df = pd.read_csv(outfile, sep="\t", header=None, names=['ts','uid','id.orig_h','id.orig_p','id.resp_h','id.resp_p','proto','service','duration','orig_bytes','resp_bytes','conn_state','local_orig','missed_bytes','history','orig_pkts','orig_ip_bytes','resp_pkts','resp_ip_bytes','tunnel_parents','threat','sample'])
