# Discord slash-command learning bot

A small discord.py bot implementing slash commands for latency, greetings and randomized dice/coin/roulette demonstrations.

**Status:** Learning repository. Source reviewed on 29 November 2026 at `29c44ab31823`. This status does not imply production readiness.



## What is implemented

| Location | Responsibility |
|---|---|
| [bot.py](bot.py) | All command handlers and startup validation |
| [.gitignore](.gitignore) | Ignored local configuration |

**Stack:** Python, discord.py, python-dotenv.

## Setup and run

Commands below start in the repository root unless an explicit directory change is shown.

DISCORD_TOKEN and numeric GUILD_ID are required. The code validates GUILD_ID but calls bot.tree.sync() without a guild argument. No dependency manifest is tracked.

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install discord.py python-dotenv
# Set DISCORD_TOKEN and GUILD_ID in a private .env file.
.\.venv\Scripts\python bot.py
```

## Verification

No automated tests are tracked. Review command bounds locally; connecting the bot to Discord is a separate live check that was not performed.

Runtime tests were not rerun for this repository during the documentation audit. Commands and source paths were checked against the snapshot; environment-dependent behavior remains unverified.

## Known limitations

- Command synchronization is global despite the guild-oriented log text.
- Roulette colors are derived from parity rather than a real roulette color table.
- This is a learning exercise, not a major portfolio centerpiece.

## Proposed next step

Add a dependency manifest and a short manual command checklist if maintaining it; otherwise exclude it from featured projects.

## License

No project license file is present at the repository root in this snapshot. No new license has been selected; retain all existing third-party notices.
