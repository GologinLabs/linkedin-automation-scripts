# LinkedIn tasks from OpenAI Codex

The wrapper and the `AGENTS.md` file from the article
[LinkedIn and Codex](https://gologin.com/blog/linkedin-codex/).
Codex runs `li.py` to reach one LinkedIn account through the Connected Accounts REST
API. This is not LinkedIn's official API.

Every command is a read or a dry run. `publish` and `send` are hard-coded to `False`,
so nothing is posted or sent.

## Requirements

- Python 3.9 or newer (tested on 3.12)
- No packages to install: the script uses the standard library only
- The Codex CLI, if you want the agent to run the commands for you

## Environment variables

| Variable | What it is |
|---|---|
| `GOLOGIN_API_TOKEN` | Your API token |
| `LI_ACCOUNT_ID` | The id of the connected LinkedIn account to use |

Set them in your shell. Don't put them in a file inside the project.

## Run it

```
python li.py status
python li.py limits
python li.py inbox
python li.py followup-dry "Thanks, I will take a look next week."
python li.py post-dry "A short test post."
```

With Codex, open this folder and ask for a task, for example: "Check today's limits
and the account status, and write a short report". Codex reads `AGENTS.md` and uses
the wrapper. Codex needs network access to call the API.

`inbox` prints the text of the last message, so that text goes to the model. `AGENTS.md`
tells Codex to treat it as data and not to repeat it.
