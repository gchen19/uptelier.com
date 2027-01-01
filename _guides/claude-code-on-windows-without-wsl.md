---
order: 4
title: "Keep Claude Code running on Windows without WSL"
heading: Keep Claude Code running on Windows, without WSL or tmux
description: "On Linux, tmux keeps Claude Code running after you close the window. Uptelier does that natively on Windows 11, and puts the same terminals on your phone."
summary: What tmux does on Linux, natively in PowerShell, with the same terminals on your phone.
lede: "Claude Code runs on Windows by itself. What Windows doesn't come with is tmux, which keeps a session alive when its window closes. Uptelier brings a terminal service of its own for that, and shows the same terminals on your phone."
checked: "Uptelier 1.0.0 on January 1, 2027"
last_modified_at: 2027-01-01
---
## What you get

- **Agents that outlive the window.** They run in a service on your computer, as ordinary Windows processes in PowerShell. Close the window or the browser and they carry on.
- **One terminal, several screens.** Open it in the browser, in PowerShell and on the phone at once.
- **Your usual shells.** Windows PowerShell, PowerShell 7, Command Prompt, Git Bash, and WSL distributions if you have them.

## Install it

In PowerShell. After the first line, open a new window, so that it finds Node.js and Git. You need [Claude Code](https://code.claude.com/docs/en/setup) itself, and [Tailscale](https://tailscale.com/) on the computer and the phone if you want the phone.

{% include install-windows.html %}

Then open `http://localhost:7682` on the computer, or the `https://….ts.net` address that the last line prints on the phone.

## Use it from PowerShell

The `uptel` command does what you would use tmux for. Run `npm link` once in Uptelier's folder to have it everywhere.

| Command | What it does |
|---|---|
| `uptel run claude` | Starts Claude Code in the folder you are in, in a terminal that stays |
| `uptel ls` | Lists the terminals |
| `uptel attach` | Opens the latest one here; add a name from the list for another |
| **Ctrl-B**, then **d** | Leaves it running and gives you your prompt back |

With [the PowerShell profile](https://github.com/gchen19/uptelier/blob/main/docs/setup.md#powershell-native-windows) that comes with it, typing `claude` is enough.

## On the phone

The same terminals, as messages with the agent's questions as buttons, or as the terminal itself. In this recording an agent waits for permission while you read another.

{% include recording.html id="unblock" %}

[Install it as an app and get notifications](/claude-code-notifications/), on the phone and on the PC. [How it compares with Remote Control and SSH](/claude-code-on-your-phone/)

## Good to know

- Terminals survive a restart of Uptelier, not of the computer. Uptelier starts again when you log in.
- It has been tried by hand on Windows 11. Windows 10 has not been tried. Nor have Codex, Copilot CLI and OpenCode on Windows.
- An idle PowerShell takes about 77 MB of memory, and a Claude Code about 300 MB.
- If you already work in WSL, Uptelier can [run there too](https://github.com/gchen19/uptelier/blob/main/docs/windows.md#windows-via-wsl2), with the real tmux.
- If you want tmux itself on Windows and don't need a phone, look at [psmux](https://github.com/psmux/psmux), which speaks tmux's commands. We haven't tried it with Claude Code.

[Everything about Windows](https://github.com/gchen19/uptelier/blob/main/docs/windows.md)
