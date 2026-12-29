# Privacy

What the SOLUNA EXP Overlay keeps on your PC, and the only things it ever sends.

- **Your log, your notes and your settings stay on your PC**, in `%APPDATA%\SolunaEXP`. Notes are part of your log file and are never sent anywhere.
- **A copy of your log is kept for each day** (the last 7 days), in the `backups` folder next to it. To go back to one, close the overlay and copy it over `exp_log.json`.
- **Potions stay here too.** Your potion counts, prices and costs are never sent anywhere.
- **Nothing goes to the guild unless you link.** If you paste a code from `/overlay link` in Settings, the overlay sends the SOLUNA guild bot a report once a minute while you train (and for three minutes after you stop): EXP and mesos gained this run, seconds tracked, EXP/hr, mesos/hr, your level, class, map name, party size and the overlay's version. Never your character's name, chat, a picture, your log or your notes. **Unlink** in Settings stops it; `/overlay unlink` in Discord makes the code useless.
- **Your code is a password.** It is kept in the overlay's settings file on your PC. Don't share that file or a screenshot of the code. The bot only keeps a scrambled form of it.
- **What the guild sees.** Officers and members can see your EXP/hr on the map board you're seated on, a summary of your session, and the EXP leaderboard.
- **Nothing is ever sent to mcwo.app**, the original project's website: no runs, no health reports, no bug reports. The code that did so in the original is switched off in this copy.
- **The update check** (on by default, can be turned off in ⚙) asks GitHub for the newest version of this copy. GitHub sees your internet address and the overlay's version, like any website you visit.
- **Buttons that open your browser** (Best maps, Report a bug, the update's download page) only do it when you click them. Best maps puts your level, party size and class in the website's address, so that website sees them.
- **It only looks at the screen.** It never reads or changes the game's files or memory, and never sends the game any input.
