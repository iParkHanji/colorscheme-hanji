# Hanji status line for Claude Code

A small shell script for the Claude Code status line. It shows the working directory, git branch, model, context left and session cost. It uses the terminal's ANSI colours, so the colours come from your terminal's Hanji theme and follow light and dark switching.

## Files

- `statusline.sh`: the status line script (hand-written).

## What it prints

Example (colours not shown):

    ~/projects/demo main [Opus] 25% $0.01234

- Vim mode, only when Claude Code reports one: `N` (blue) for NORMAL, `I` (green) for other modes.
- Working directory, with the home folder shortened to `~` (cyan).
- Git branch (magenta), or the short commit when HEAD is detached. ` wt` follows the branch inside a linked worktree.
- Model display name in brackets (orange).
- Context remaining in percent: green above 30, orange from 11 to 30, red at 10 or less. Hidden when Claude Code reports no value.
- Session cost in USD (dim), hidden when it is missing or `0`.

The script reads these fields from the JSON that Claude Code sends on stdin: `workspace.current_dir` (or `cwd`), `model.display_name`, `context_window.remaining_percentage`, `cost.total_cost_usd` and `vim.mode`.

## Requirements

- `jq`
- `git` (the branch part is skipped outside a git repository)
- A terminal with the Hanji theme loaded (see the `*-hanji` folders for your terminal). Without it, ANSI colours 1 to 6 and 8 use whatever palette the terminal has.

## Install

1. Make the script executable:

       chmod +x /path/to/colorscheme-hanji/cc-statusline-hanji/statusline.sh

2. Add a `statusLine` entry to `~/.claude/settings.json` (user settings), or to a project's `.claude/settings.json`:

       {
         "statusLine": {
           "type": "command",
           "command": "/path/to/colorscheme-hanji/cc-statusline-hanji/statusline.sh"
         }
       }

   Claude Code also accepts the optional `padding` and `refreshInterval` fields, and `hideVimModeIndicator: true` to hide the built-in `-- INSERT --` text, because this script draws the vim mode itself.

3. Restart Claude Code, or start a new session.

## Test it without Claude Code

Pipe sample JSON into the script:

    echo '{"workspace":{"current_dir":"/tmp"},"model":{"display_name":"Opus"},"context_window":{"remaining_percentage":25},"cost":{"total_cost_usd":0.01234},"vim":{"mode":"NORMAL"}}' | bash /path/to/colorscheme-hanji/cc-statusline-hanji/statusline.sh

## Notes

- The colour comments in the script list the hex values that ANSI colours 1 to 6 and 8 have in the Hanji terminal themes.

The `statusLine` syntax follows the Claude Code documentation. The script was run with sample JSON under bash, with `jq` and `git` installed, and printed the expected escape codes for each field. It was not run inside a live Claude Code session.

## License

MIT. See [LICENSE](../LICENSE).
