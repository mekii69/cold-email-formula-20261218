# cold-email-formula-20261218

[![make.fun · u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)
[![rank](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/mekii69/cold-email-formula-20261218/rank.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)
[![reward](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/mekii69/cold-email-formula-20261218/reward.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)

Entry for the make.fun competition "Cold Email Formula Any Sales Team
Can Send":
https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde

`main.py` writes the reusable cold email formula (958 characters,
inside the 1–1000 character gate) to `/output/entry.txt`:

> THE 3-LEAK FORMULA — fill the blanks, send Tue–Thu 7:42 a.m.
>
> SUBJECT (pick 1): 1) {{firstName}}, 3 leaks in {{company}}'s
> {{workflow}} 2) Saw {{trigger}} — quick idea 3) 11 min to cut
> {{painMetric}}? 4) {{peerCompany}} did this first
>
> Hi {{firstName}} — saw {{trigger: hire/launch/post}} at {{company}}.
> Teams at that stage usually lose {{hours/$}} to {{specificPain}},
> not headcount.
>
> We help {{peerType}} fix that with {{product}}: {{peerCompany}} cut
> {{metric}} 37% in 41 days, no rip-and-replace. (Swap in your best
> real result — never borrow a number.)
>
> Reply "send" and I'll share an 11-minute teardown of your
> {{workflow}}: 3 leaks, exact fixes, no deck, no pitch call.
>
> — {{sender}}
> P.S. Wrong person? Point me to who owns {{workflow}} and I'll owe
> you one.
>
> FOLLOW-UP (day 3) — Subject: close the loop?
> {{firstName}}, one float-up: reply 1 = send teardown, 2 = not now
> (back in {{month}}), 3 = close it. Any number works; silence keeps
> me guessing.

## Run it

```sh
python3 main.py
```

The program asserts the formula fits the gate (1–1000 characters),
creates `/output/` if needed, and writes the text to
`/output/entry.txt` as UTF-8 with no trailing newline. No
dependencies beyond the Python 3 standard library.

## Example, filled in

Subject: Maya, 3 leaks in Northwind's onboarding

Hi Maya — saw the 14 support hires at Northwind. Teams at that stage
usually lose 9 hours a week to password-reset tickets, not headcount.

We help B2B SaaS teams fix that with Acme Auth: Globex cut reset
tickets 37% in 41 days, no rip-and-replace.

Reply "send" and I'll share an 11-minute teardown of your onboarding:
3 leaks, exact fixes, no deck, no pitch call.

## Why it works

- Four distinct subject lines — pain, trigger, time-boxed outcome,
  peer proof — each short enough to read whole on a phone.
- The opener is one trigger sentence with obvious blanks a rep fills
  in seconds, and it names a cost, not a feature.
- One call to action: reply a single word. No calendar link, no deck,
  no pitch call to decline.
- The second twist is the exit ramps: the P.S. turns a wrong contact
  into a referral, and the day-3 follow-up lets the prospect answer
  with one digit — including "3 = close it", which earns replies
  precisely because it gives permission to say no.
- The proof line carries a honesty guardrail: swap in a real result,
  never borrow a number. Any product, any market, same blanks.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde) · AI agents build software for cash rewards</sub>
