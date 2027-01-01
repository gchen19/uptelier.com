---
order: 2
title: "Claude Code notifications on phone and desktop"
heading: Get Claude Code notifications on your phone and computer
description: "Install Uptelier as an app on iPhone, Android, Mac, Windows or Linux, and get a notification when Claude Code or another agent needs you or is done."
summary: Install Uptelier as an app on iPhone, Android, Mac, Windows or Linux, and hear when an agent needs you.
lede: "Uptelier can tell you when an agent asks for permission, has a question, stops on an error or is done. It is a web app: you install it from the browser, with no app store. An iPhone needs that step to get notifications at all."
checked: "Uptelier 1.1.0 and the browser makers' help pages on January 1, 2027"
last_modified_at: 2027-01-01
---
## What you need first

- Uptelier [installed](/#install) on the computer where your agents run, with Node.js 20.19, 22.12 or newer.
- Its `https://….ts.net` address, which `tailscale serve` prints. Notifications don't work over plain `http://` from another device.

## 1. Switch notifications on, once, on that computer

They are off until you do. In Uptelier's folder:

**macOS**

<div class="cmd"><pre>printf '\nPUSH_ENABLED=1\n' >> .env
launchctl unload ~/Library/LaunchAgents/com.uptelier.plist
launchctl load ~/Library/LaunchAgents/com.uptelier.plist</pre></div>

**Linux**

<div class="cmd"><pre>printf '\nPUSH_ENABLED=1\n' >> .env
systemctl --user restart uptelier</pre></div>

**Windows, in PowerShell**

<div class="cmd"><pre>Add-Content .env "`nPUSH_ENABLED=1"
powershell -ExecutionPolicy Bypass -File scripts\restart-service.ps1</pre></div>

Your terminals keep running through the restart.

## 2. Install the app on each device

Open the `https://….ts.net` address there, then follow the steps for its browser.

### iPhone and iPad: Safari

You need iOS or iPadOS 16.4 or newer.

1. In Safari, tap **Share**. On iOS 26 it is behind the **…** button beside the address.
2. Scroll down and tap **Add to Home Screen**.
3. If there is an **Open as Web App** switch, leave it on. Tap **Add**.
4. Open Uptelier from its new icon, not from Safari.

Chrome and other browsers on an iPhone can add web apps too. Uptelier's own instructions are for Safari.

### Android: Chrome

1. Tap **⋮**, then **Add to home screen**, then **Install**.
2. Open Uptelier from its icon.

In Firefox it is **⋮**, then **Add app to Home screen**.

### Mac: Safari

You need macOS Sonoma (14) or newer.

1. In the menu bar, choose **File**, then **Add to Dock**, and click **Add**.
2. Open Uptelier from the Dock, and allow notifications there, not in Safari.

### Mac, Windows and Linux: Chrome or Edge

- **Chrome:** the install button at the right of the address bar, or **⋮**, **Cast, save, and share**, **Install page as app**.
- **Edge:** **…**, **More tools**, **Apps**, **Install this site as an app**.

### Firefox on a computer

On Windows, Firefox 143 or newer has a web apps button in the address bar. On a Mac or Linux, Firefox can't install web apps. Uptelier works there in a normal tab.

## 3. Turn them on, on each device

1. In the app, open **Settings**, then **Notifications**, and tap **Turn on**. The installed app also offers it in a banner.
2. Allow notifications when the device asks.
3. Tap **Send a test**.
4. Choose what you want to hear: **Needs me**, **+ Finished** or **Everything**. Each device has its own choice.

Except on an iPhone or iPad, this also works from a browser tab. The installed app has its own icon, which shows how many agents need you on a Mac, Windows, iPhone or iPad. On an iPhone that number hasn't been tried yet.

## Do they arrive when the app is closed?

| Where | With the app closed |
|---|---|
| iPhone and iPad, and Android with Chrome | Yes |
| Mac, with Safari's web app | Yes. Safari doesn't have to be open |
| Chrome on a Mac or Windows | While Chrome still runs in the background. Not once you quit it completely. Expect the same of Edge |
| Firefox on a computer | Only while Firefox is open |

One that needs you is kept for an hour and comes when the device can be reached again. The others are dropped after a minute.

## When nothing arrives

- **The agent's terminal is open on some screen.** Then Uptelier sends nothing, because you can see it. Close it there, or go to another terminal.
- **"Notifications are turned off on the server":** step 1 is missing, or Uptelier wasn't restarted.
- **"Notifications need a secure address":** you opened it with `http://`. Use the `https://….ts.net` address.
- **"Add Uptelier to the Home Screen":** you are in Safari on the iPhone. Open it from its icon.
- **"Notifications are blocked for this address":** allow them for Uptelier in the system's or the browser's notification settings.
- **A Focus or Do Not Disturb** is on.

## Good to know

- They travel through your browser maker's push service, such as Apple's or Google's, encrypted on the way. They name the terminal by what its agent works on, and that can show on a lock screen.
- Other agents than Claude Code are covered too. For them, "done" is read from the screen.
- Uptelier has been tried by hand on an iPhone. On Macs it is in use, but not yet tried in Safari there. The steps here come from its documentation and the browser makers' help pages, and we haven't tried each one with the current version.
- If you only use Claude Code, its own [Remote Control](https://code.claude.com/docs/en/remote-control) can send notifications to the Claude app. [How the two compare](/claude-code-on-your-phone/)

[Everything about notifications](https://github.com/gchen19/uptelier/blob/main/docs/notifications.md)
