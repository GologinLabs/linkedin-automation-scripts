# LinkedIn tasks from Claude Code

The wrapper and the `CLAUDE.md` file from the article
[LinkedIn MCP for Claude Code](https://gologin.com/blog/linkedin-mcp-claude-code/).
Claude Code runs `li.py` to reach one LinkedIn account through the Connected Accounts
REST API. This is not LinkedIn's official API.

Every command is a read or a dry run. `publish` and `send` are hard-coded to `False`,
so nothing is posted or sent.

## Requirements

- Python 3.9 or newer (tested on 3.12)
- `pip install requests`
- Claude Code, if you want the agent to run the commands for you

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
python li.py reply-dry "Thanks, I will take a look next week."
python li.py post-dry "A short test post."
```

With Claude Code, open this folder and ask for a task, for example: "Check today's
limits and the account status". Claude Code reads `CLAUDE.md` and uses the wrapper.

`inbox` prints the text of the last message, so that text goes to the model. `CLAUDE.md`
tells Claude Code to treat it as data and not to repeat it.
