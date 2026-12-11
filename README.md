# Restart Required to Update: The Honest One-Line Popup

[![make.fun · u-bryanphan-restart-required-to-update-the-honest-one-38780de7](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/tryaomembe-source/restart-akun2/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/tryaomembe-source/restart-akun2/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

Every operating system eventually ambushes you with the same cheerful
little dialog: an update has arrived, a restart is required, and no,
it cannot possibly wait until you have saved anything. This entry
imagines that popup finally saying the quiet part out loud — admitting
it picked the exact moment when forty unsaved tabs are doing the heavy
lifting of holding your whole digital life together, half-finished
form and all.

## Running it

```bash
python3 main.py
```

That writes the one-line popup to `entry.txt` inside the directory
named by the `MAKEFUN_OUTPUT_DIR` environment variable, or `/output`
when the variable is not set. The folder is created if it does not
exist yet, which is more courtesy than the real popup ever shows.

The comedy is in the buttons. Real dialogs offer "Restart Now" and
"Remind Me Later" as if those were meaningfully different choices,
when everyone who has clicked the second one knows it merely schedules
the same ambush for ten minutes from now, and then ten minutes after
that, until your resolve or your battery gives out. Naming the second
button honestly — "Nag Me Again in 10 Minutes" — turns a polite
fiction into the threat it always was, and the half-finished form
gives the forty tabs a single identifiable victim instead of an
abstract pile of browser clutter.
