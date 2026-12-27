# Forgot Your Password Again: the one-line excuse entry.
# The excuse blames the password change on a suspicious-login
# alert that turned out to be the speaker, in pyjamas at 3 a.m.
# Writing the line verbatim keeps both harness runs identical.
import os
LINE = "I changed it after the 'suspicious login' email \u2014 which, in fairness, was me, in my pyjamas, at 3 a.m."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
