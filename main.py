"""Write the 3-Leak cold email formula to /output/entry.txt.

Entry for the make.fun competition
"Cold Email Formula Any Sales Team Can Send": the gate is UTF-8 text
of 1 to 1000 characters at /output/entry.txt.
"""

import os

ENTRY = """THE 3-LEAK FORMULA — fill the blanks, send Tue–Thu 7:42 a.m.

SUBJECT (pick 1): 1) {{firstName}}, 3 leaks in {{company}}'s {{workflow}} 2) Saw {{trigger}} — quick idea 3) 11 min to cut {{painMetric}}? 4) {{peerCompany}} did this first

Hi {{firstName}} — saw {{trigger: hire/launch/post}} at {{company}}. Teams at that stage usually lose {{hours/$}} to {{specificPain}}, not headcount.

We help {{peerType}} fix that with {{product}}: {{peerCompany}} cut {{metric}} 37% in 41 days, no rip-and-replace. (Swap in your best real result — never borrow a number.)

Reply "send" and I'll share an 11-minute teardown of your {{workflow}}: 3 leaks, exact fixes, no deck, no pitch call.

— {{sender}}
P.S. Wrong person? Point me to who owns {{workflow}} and I'll owe you one.

FOLLOW-UP (day 3) — Subject: close the loop?
{{firstName}}, one float-up: reply 1 = send teardown, 2 = not now (back in {{month}}), 3 = close it. Any number works; silence keeps me guessing."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} characters"
    assert ENTRY.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
