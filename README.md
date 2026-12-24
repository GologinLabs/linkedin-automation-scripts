# LinkedIn automation scripts

Python scripts from three Gologin articles. They reach a LinkedIn account through the [Connected Accounts REST API](https://gologin.com/connected-accounts/linkedin-api/). This is not LinkedIn's official API.

Scripts by [Kevin Meneses](https://gologin.com/author/kevin-meneses/) ([@Kevinelectronics](https://github.com/Kevinelectronics)). Maintained by [Gologin](https://gologin.com), which makes Connected Accounts.

| Folder | What it does | Article |
|---|---|---|
| [`claude-code`](claude-code) | A wrapper script and a `CLAUDE.md` file: Claude Code checks the account and drafts a post and a reply | [LinkedIn MCP for Claude Code](https://gologin.com/blog/linkedin-mcp-claude-code/) |
| [`codex`](codex) | A wrapper script and an `AGENTS.md` file: Codex writes a daily report and drafts a follow-up and a post | [LinkedIn and Codex](https://gologin.com/blog/linkedin-codex/) |
| [`messages`](messages) | Reads the inbox, dry-runs a reply and receives new messages by webhook | [How to Automate LinkedIn Messages](https://gologin.com/blog/how-to-automate-linkedin-messages/) |

Every write is a dry run. `send` and `publish` are set to `False` in the code, so nothing is sent or posted.

## Set up

You need Python 3.9 or later, a Gologin API token and a LinkedIn account connected in [Connected Accounts](https://gologin.com/connected-accounts/).

```bash
git clone https://github.com/GologinLabs/linkedin-automation-scripts
cd linkedin-automation-scripts
```

The README in each folder lists its packages, environment variables and commands. The token variable is `GOLOGIN_API_TOKEN` in `claude-code` and `codex`, and `GOLOGIN_TOKEN` in `messages`.

## Before you use it

- LinkedIn's User Agreement restricts third-party automation, so any tool of this kind carries a risk of account restriction.
- Use the scripts only with accounts whose owners agreed to it.
- Names and message text are personal data. The `inbox` command prints the last message, so its text goes to the AI model.

## License

[MIT](LICENSE)
