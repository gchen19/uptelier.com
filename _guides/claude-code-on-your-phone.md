---
order: 1
title: "Use Claude Code from your phone: 3 ways compared"
heading: How to use Claude Code from your phone
description: "Claude Code's Remote Control, a terminal app over SSH, or a page your own computer serves: what each needs, where the conversation goes, and which one fits you."
summary: Remote Control, SSH with tmux, or Uptelier. What each one needs, and when it is the better choice.
lede: "Three ways work today: Claude Code's own Remote Control, a terminal app over SSH, or a page that your computer serves to your phone. Uptelier is one of the third kind. We make it, so here is also when the others are the better choice."
checked: "Uptelier 1.0.0 and Claude Code's documentation on January 1, 2027"
last_modified_at: 2027-01-01
---
## Which one fits

- **You only use Claude Code and have a Claude subscription:** start with [Remote Control](https://code.claude.com/docs/en/remote-control). It is built in and takes one command.
- **You live in the terminal and rarely type much on the phone:** SSH with tmux.
- **You run several agents, or they make things you have to look at:** Uptelier. It puts Claude Code, Codex, OpenCode and others on one page, and opens CAD parts, boards and chip layouts as well as code.

<div class="scroll"><table class="stack">
 <caption>The three ways side by side</caption>
 <thead><tr><th scope="col"><span class="vh">What</span></th><th scope="col">Uptelier</th><th scope="col">Remote Control</th><th scope="col">SSH and tmux</th></tr></thead>
 <tbody>
  <tr><th scope="row">Agents</th><td data-l="Uptelier">Claude Code, Codex, Antigravity CLI, OpenCode, Copilot CLI, and any other terminal agent</td><td data-l="Remote">Claude Code</td><td data-l="SSH">Any</td></tr>
  <tr><th scope="row">What you need</th><td data-l="Uptelier">Node.js, tmux (not on Windows), and Tailscale or another private network</td><td data-l="Remote">A Claude Pro, Max, Ultra, Team or Enterprise plan. API keys don't work</td><td data-l="SSH">An SSH server, tmux, an app on the phone, and a way to reach the computer</td></tr>
  <tr><th scope="row">On the phone</th><td data-l="Uptelier">A web page: messages with questions as buttons, or the terminal</td><td data-l="Remote">The Claude app, or claude.ai/code</td><td data-l="SSH">The terminal</td></tr>
  <tr><th scope="row">Between phone and computer</th><td data-l="Uptelier">Your private network</td><td data-l="Remote">Anthropic's servers, which store the transcript while it is connected</td><td data-l="SSH">Your own connection</td></tr>
  <tr><th scope="row">CAD parts, boards, chip layouts</th><td data-l="Uptelier">Open in the page</td><td data-l="Remote">Its documentation doesn't mention them</td><td data-l="SSH">No</td></tr>
 </tbody>
</table></div>

With all three the agent runs on your computer, which has to stay on, and the agent still sends its work to its own model provider.

## What it is like in Uptelier

One agent stops to ask permission while you read another. A banner names it, shows the command it wants to run, and you answer there.

{% include recording.html id="unblock" %}

- **The same live terminal.** The computer and the phone can have one terminal open at once. What you type on one shows on the other.
- **Pick up a conversation from the desk.** **+**, then **Continue a Claude conversation**, lists the 40 newest of the last 30 days, also those you started outside Uptelier.
- **Notifications.** Your phone can tell you when an agent asks something or is done, also with the page closed. They are off until you [set them up](/claude-code-notifications/), and an iPhone needs the page on its home screen.
- **Check the work.** Changed files and colored diffs, and [the parts and boards themselves](/cad-pcb-and-chip-files/).

## Set it up

1. [Install Uptelier](/#install) on the computer where Claude Code runs: macOS, Linux or Windows.
2. Install [Tailscale](https://tailscale.com/) on the computer and the phone, and sign in to the same account on both.
3. On the computer, run `tailscale serve --bg http://localhost:7682` (with `sudo` in front on macOS and Linux). It prints an `https://….ts.net` address.
4. Open that address on the phone, tap **+** and start Claude.
5. Add it to the home screen and turn on notifications: [the steps for iPhone, Android and computers](/claude-code-notifications/).

## Questions

### Does Claude stop when I close the page or lock the phone?

No. It runs in a terminal on your computer, and the page only shows it. It also keeps running when Uptelier itself restarts. It ends when the computer restarts.

### Does it work with an API key instead of a subscription?

Yes. Uptelier shows the terminal Claude Code runs in, however Claude Code is signed in. Only the display of what is left of your plan needs a plan.

### Is it safe to reach my terminal this way?

Whoever can reach Uptelier has a terminal on your computer, as you, and there is no login of its own. That is why it listens only on the computer itself, and Tailscale lets in your other devices. Don't put it on the open internet. [What it guards against, and what it doesn't](https://github.com/gchen19/uptelier/blob/main/security.md)

### Does it work with Codex, OpenCode and the others?

Yes, with differences. Claude Code has the most complete support. Codex and Copilot CLI have been tried without an account, so parts of their messages view are untested, and their terminal is a tap away. [All known limitations](https://github.com/gchen19/uptelier/blob/main/docs/limitations.md)

### iPhone or Android?

It is a web page, so both. It has been tried by hand on an iPhone. Recent versions haven't been tried on a real Android phone.
