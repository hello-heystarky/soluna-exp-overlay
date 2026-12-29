<h1><img src="docs/icon.png" width="40" align="top"> SOLUNA EXP Overlay</h1>

**The SOLUNA guild's EXP tracker for MapleStory Classic World.** A small window sits next to the game and shows how fast you're leveling and making mesos. Link it to the guild's Discord bot and your map's board shows your EXP/hr live, and the bot answers your check-ins for you while you train.

**[Download it here](../../releases/latest)** (Windows 10 or 11)

It is a changed copy of **[Maple Classic Exp Overlay](https://github.com/beanguri/Maple-Classic-Exp-Overlay) by beanguri**, who wrote all the screen reading. Thank you. If you're not in SOLUNA, use the original.

![The overlay next to MapleStory, while farming](docs/screenshot-game.jpg)

*(Pictures are from the original. This copy looks the same in violet.)*

## It only looks

It reads your game screen, like a screenshot would. It never reads or changes the game's files or memory, and **never sends the game any input**: no clicks, no keys, nothing a bot does.

## What it shows

- **EXP per hour**, for your whole session and for the last 5 minutes, and how long until your next level
- **Mesos per hour**, read from your inventory, and **net mesos per hour** (minus what your potions cost)
- **A log of every map you farm**: EXP/hr and mesos/hr there, at which level and class, solo or in a party

## How to install

1. Go to the **[download page](../../releases/latest)** and, under **Assets**, click the **SOLUNA-EXP-Overlay-v….zip** file. (Not "Source code".)
2. **Right-click** the zip in your Downloads folder, choose **Extract All...**, then **Extract**. Double-clicking it isn't enough.
3. Open the new folder, then **SOLUNA EXP Overlay** inside it, and double-click **SOLUNA EXP Overlay.exe**.

**"Windows protected your PC"?** Click **More info**, then **Run anyway**. Windows shows this for any new program that isn't signed by a company.

**Keep the whole folder together:** the program needs the files next to it.

## Link it to the guild (optional)

1. In the SOLUNA Discord, run **`/overlay link`**. The bot shows you a code, once, only to you.
2. In the overlay, open **⚙ Settings**, find **Link to SOLUNA**, paste the code and click **Link**. It answers "Linked as *your name*".
3. Train. That's it.

While you train, the overlay tells the bot your level, class, map, party size and your EXP and mesos numbers, once a minute. **Never your character's name, chat or pictures.** Treat the code like a password. **Unlink** in Settings stops it, and `/overlay unlink` in Discord cancels the code. Without a code, nothing is sent to the guild at all. More in [Privacy](docs/privacy.md).

## How to use it

1. **Start MapleStory**, then the overlay. It finds the game window by itself.
2. **Don't cover** the minimap, the EXP bar, the mesos at the bottom of your inventory or the party list with the overlay. It tells you if it's in the way.
3. **Press Start** and play. It pauses by itself after 15 seconds without EXP or when you leave the map, and carries on at your next EXP.
4. **For mesos,** open your inventory when you start and now and then.

Everything else is in **[the full guide](docs/guide.md)**.

## Something wrong?

Tell an officer in Discord, or click **Report a bug** in ⚙ Settings. Please don't report problems with this copy to the original project.

## Licence

[MIT](LICENSE). Original work © its author (beanguri); changes for SOLUNA are under the same licence. This copy never sends anything to the original project's website. [For developers](docs/developers.md).
