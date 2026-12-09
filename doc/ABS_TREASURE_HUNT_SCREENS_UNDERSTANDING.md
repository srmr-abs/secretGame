# ABS Treasure Hunt: Screen-by-Screen Understanding

**Source:** the meeting recording `Meeting in Collab-20261208_140612-Meeting Recording.mp4` (about 12.5 min). The speech is in Tamil with English terms.
**Transcript:** `generated/abs-treasure-hunt-meeting-transcript.md` (ElevenLabs Scribe v2). Timestamps below refer to it.
**Screen names and labels:** from the wireframes in `design/wireframes/finalGameFlowchart/` that were shown on screen during the meeting.

> This is my understanding of your explanation. Items marked **Confirm** are unclear, inconsistent, or unfinished and need your decision.

---

## 1. Game overview

- A **competitive multiplayer** game with **two teams, Blue and Red**, racing each other.
- Each team completes a chain of tasks (7 stages), finds the treasure and collects the coins inside.
- **The first team to open the treasure wins. The other team loses.**
- Teamwork is required. Several tasks need one player to help another, or all players together.
- **Power-ups** (Web, Sticky Trap, Shield) let teams interfere with the opponent from the first stage onward.

### Stage flow

| # | Screen | Short description |
|---|---|---|
| 0 | Host lobby (create match / share link) | Host creates the match, players join and wait |
| 1a | Controls / settings | Player picks keyboard or on-screen controls |
| 1 | Island Drop | Both teams land on the island at separate start points |
| 2 | Forest Power-Ups | Roam the forest and collect Web, Shield, Sticky Trap |
| 3 | Vanishing Bridge | Cross a broken bridge using a lever, a pressure plate and teamwork |
| 4 | Fragmented Map Clues | Each player gets one map piece, then the team shares clues by talking |
| 5 | Cave Maze | Hexagon maze with doors and dead ends, guided by the clues |
| 6 | Floating Stones | Jump across sinking and cracking stones on a river |
| 7 | Boat + Treasure | Repair a boat from scattered parts, auto-sail to the treasure |
| 8 | Treasure Hands Unlock | All team members put a hand on the treasure |
| 9 | Treasure Opens | Coins are collected |
| 10 | Victory / Match Lost | Result screen with Play Again / Back to Lobby |

---

## 2. Screen 0: Host Lobby / Create Match (`00:00:18` to `00:01:17`)

**What you explained**
- Players join through **one common link** that is given to both teams.
- A player opens the link, enters a **username**, and joins.
- The **host starts** the game. Until then everyone **waits in the lobby**.
- When the host starts, all players move into the game together.

**What the wireframe shows**
- Title "ABS TREASURE HUNT", host controls, and a **SET SAIL** (start) button.
- A "Waiting for both crews" status with a **minimum of 3 players per team**.
- Two crew panels (Blue and Red) with player slots such as "Asha, Ravi, waiting…" and crew counters (2/3, 1/3).
- A single invite link ("th.game/7K2Q") with a **Copy Link** button.
- After joining, a player can **swipe to switch team** (to Red or to Blue).

**Understanding**
- The host creates the match and shares one link. Players join, choose a username, and pick or switch a team in the lobby.
- The host can start only when both teams have enough players.

**Action item you mentioned:** *"The current lobby screen is missing, fix it."* (`00:01:05`). The lobby screen needs to be added or corrected.

**Confirm**
- Is the minimum really 3 per team, and what is the maximum?
- Do players pick a team, or does the host assign them? You mentioned the link and username only. The wireframe shows swipe-to-switch.
- At one point you said "username password, sorry, username". I understood this as **username only, no password**.

---

## 3. Screen 1a: Controls Settings (shown in the wireframes, not discussed in the audio)

- The player chooses between **keyboard controls** and **on-screen controls**.
- Controls listed: move left/right (arrow keys), jump (Space), climb, Web, Shield, Sticky Trap, Rescue.
- Tapping **Apply** confirms the choice.

**Confirm:** you did not explain this screen. Is it shown to every player once, before the island drop?

---

## 4. Screen 1: Island Drop / Race Start (`00:01:17` to `00:01:43`)

**What you explained**
- When the host starts, players enter an **island forest surrounded by water**.
- **Blue team and Red team land separately**, each at its **own start point**.
- From here they **roam the forest** toward the first task area.

**What the wireframe shows**
- The island with a Blue start point and a Red start point, a "Forest" direction arrow, and a stage header ("Race to the Treasure, Stage 1/7").
- A power-up tray (Web, Shield, Sticky Trap), all empty at the start.

**Player interaction:** each player controls their own character and moves freely. Nothing is solved on this screen. It only gets players into the forest.

---

## 5. Screen 2: Forest Power-Ups (`00:01:43` to `00:03:09`)

**What you explained**
- Power-ups are scattered around the forest. Players **walk to them and collect them**.

| Power | Effect (as you described it) |
|---|---|
| **Web** | Thrown at an opponent. The target **cannot move** while it is active (about **60 seconds**). |
| **Sticky Stamp / Sticky Trap** | Placed on an opponent. The target **moves slowly**. |
| **Shield** | Protects the user. If an opponent uses Web on you while shielded, **it has no effect**. Lasts about **60 seconds**, during which nobody can affect you. |

- A collected power is **valid for only 2 minutes**. If it is not used in that time it **disables and disappears**, and the player must collect it again.
- Powers can be used on **opponent team members**.
- After collecting powers, players head to the next stage.

**Wireframe notes:** a "Use within 2:00" countdown on each power, a **Webbed 3s** label, and "Blue only / Red only" path arrows toward the bridge area.

**Confirm**
- **Web duration:** you said **60 seconds**, but the wireframe shows **"WEBBED 3s"**. Which is correct?
- **Sticky Trap duration:** how long does the slow last?
- Can a player hold more than one power at a time? Is there a cap per player?
- Does Shield last 60 seconds from activation, and can it be removed?

---

## 6. Screen 3: Vanishing Bridge (`00:03:09` to `00:05:22`)

**What you explained**
- The forest leads to a **bridge area**. Blue and Red each have **their own path and their own bridge**.
- The bridge **disappears quickly**, and when it reappears it is **broken, not whole**. It is only broken pieces.
- Each team has to get **all players across**. The bridge has a **start end and an opposite end**.
- **The lever**
  - A lever sits at the start of the bridge.
  - One player **holds the lever**. When they enter the lever area, a **shield forms around them**, so no opponent can use powers on them.
  - While the lever is held, the bridge **stays up for about 60 seconds** (it does not disappear), but it is **still broken**.
- **Crossing**
  - The other team members **jump across the broken bridge** to the opposite end.
  - At the opposite end there is a **pressure plate**. When the **first teammate stands on it**, the lever holder is **released** and can cross too.
- **Winner of the stage:** the team whose members **all reach the opposite end first**. That team gets the next task (the broken map clues).
- During this stage **opponents can still use powers** to slow you down.

**Wireframe notes:** "Hold Lever", "Pressed", "Free", "Blocked", "Open", "Free Shield", "Rope" icons, and "Blue only / Red only" lanes.

**Player interaction:** one player stays behind holding the lever (a sacrifice role), the others cross, one stands on the plate to free the holder, and then the last player crosses.

**Confirm**
- At `00:03:49` I heard "four lever press" or "four members together". I'm not sure whether it takes **4 levers**, a **4-player requirement**, or something else. Please clarify.
- If an opponent webs the player on the pressure plate, what happens?
- The wireframe shows **Rope Rescue** on this stage. Is rope rescue only for the Floating Stones stage?

---

## 7. Screen 4: Fragmented Map Clues (`00:05:22` to `00:06:16`)

**What you explained**
- On finishing the bridge, a team receives a **broken (fragmented) map**.
- **Each player sees only one fragment**, and it **fades out after 5 seconds** (so memory and communication are needed).
- The players must **talk to each other** to rebuild the path. Examples you gave:
  - Player 1: "My piece: the start, then go right."
  - Player 2: "Mine: the doors lead up."
  - Player 3: "Mine: mark at the top side, exit at the top."
- Together this tells the team how to **navigate the cave maze and reach the exit**.

**Wireframe notes:** "My piece 1/3 / 2/3 / 3/3", "Fades in 5s", "Each player sees only their own piece", a **Share Clues** area (chat or voice), and sample clue text ("Start: go right", "Doors lead up", "Exit at top!").

**Player interaction:** this is a communication puzzle. Each player memorises or notes their piece and tells teammates before it disappears.

**Confirm**
- Can the player **see the piece again** after it fades, for example with a limited number of re-views?
- Does the **team have a chat or voice channel**, or must players talk outside the game? The wireframe suggests a "Share Clues" panel.
- How many players per team? The example shows 3 pieces for 3 players. What happens with 4 or more players?
- The bridge and map were spoken as "first team gets the map first". Does the **second team** receive the map after finishing, with a **time penalty**? You said the second team also gets a map after they finish.

---

## 8. Screen 5: Cave Maze (`00:06:16` to `00:07:15`)

**What you explained**
- After crossing, teams enter a **hexagon-shaped maze**, a honeycomb of hexagons with **many doors**.
- Players **open doors** and use the clues to find the right route to the **exit**.
- The maze has **dead ends**.
- **Blue and Red have separate start points but only one shared exit**.
- Leaving the maze takes them to the Floating Stones area.

**Wireframe notes:** "Dead End" markers, "Exit", "Vision: small" (limited visibility), "You" marker, "Blue + Red views", and the power icons (Web, Shield, Sticky Trap) still shown.

**Player interaction:** players explore with limited vision, open doors, and rely on the fragmented clues. Powers are still usable here.

**Confirm**
- Do doors **open for both teams once someone opens them**, or are doors per team?
- Do all players have to exit, or only some?
- Is the maze layout the same each match, or randomised?
- Can the opponent block doors?

---

## 9. Screen 6: Floating Stones (`00:07:15` to `00:08:31`)

**What you explained**
- The exit leads to a **river with floating stones**.
- **Stones sink and rise** repeatedly in the water.
- **If a player stands on a stone, it stays up. If no one is on it, it keeps sinking and rising.**
- **Some stones are weak:** when a player jumps on one, it **cracks and breaks**, and the player **falls into the water**.
- A player who falls must **swim to the nearest stone and climb back up**.
- A player **cannot swim straight to the exit**. They have to get back on stones.
- **Rope help:** if a teammate has already reached the opposite end, they can **throw a rope** to a fallen teammate.
  - The rope helps the player **get to a stone**. It **does not carry them to the finish**.
- **Web, Sticky Trap and Shield** can all still be used here.

**Wireframe notes:** "Cracking!", "Sunk", "Sinking!", "Swimming", "Climb", "Fell in? Swim to the nearest stone", "Can't swim straight to the exit", "Ring" (rope) markers, and "Dock" at the far side.

**Player interaction:** timing and jumping, balancing risk, and help from teammates already across.

**Confirm**
- Can a player tell which stones are strong or weak? Is it visible?
- Is there a time limit while swimming, or a penalty for falling in?
- Is a stone limited to one player or can several stand on it?

---

## 10. Screen 7: Boat and Treasure (`00:08:31` to `00:09:38`)

**What you explained**
- The stage ends at a **dock area**: dense shrubs or forest with **two damaged boats**, one for Blue and one for Red.
- The **boat parts are scattered in the forest** and **hidden**.
- Each player's screen shows **which parts need fixing** (for example a wheel, wood).
- Players find the hidden items and **click on them, and the part is fixed automatically**.
- After the repairs, players go to the boat's **boarding zone** and **board automatically**.
- The boat then **sails by itself to the treasure**. **No effort is needed** during the trip.
- **Whichever team fixes its boat first reaches the treasure first.**
- **Web, Sticky Trap and Shield** can all still be used during this stage.

**Wireframe notes:** "Boat parts 1/4 hidden", "Find, carry, fit in order", "Search", "Rotten", "Boat ready", "Vision: small".

**Confirm**
- **Click vs carry:** you said the items are fixed on click. The wireframe says "Find, carry, fit **in order**". Which is it?
- "Rotten" and "Search" appear in the wireframe. Are some items fake or rotten?
- Do all players need to be in the boat before it leaves?

---

## 11. Screen 8: Treasure Hands Unlock (`00:09:38` to `00:10:03`)

**What you explained**
- When the boat reaches the treasure, **all players on the team must put a hand on the treasure** to unlock it.
- The wireframe shows a **hands counter (3/3)** and "Unlocking…".
- Opponent powers can interfere (as in earlier stages). The wireframe shows "Rivals close".

---

## 12. Screen 9: Treasure Opens

- Once all hands are on the treasure, it **opens**.
- Players **collect the coins** (the wireframe shows coin and diamond totals).

---

## 13. Screen 10: Victory / Match Lost (`00:10:03`)

**What you explained**
- **The team that opens the treasure first is the winner. The other team loses.**
- The wireframe has **Victory** (Blue) and **Match Lost** (Red) panels, the final coin count, and **Play Again** / **Back to Lobby** buttons.

**Unfinished point:** at `00:10:03` to `00:10:18` you started to explain what happens when **the opponent team arrives at the treasure** while the first team is still unlocking it, then moved on. This part is **not covered in the recording**.

**Confirm**
- If the opponent reaches the treasure first, can it **steal or contest** the unlock? Can the opponent interrupt the hand-hold?
- Does the second team get any coins, or nothing?
- Is there a **time limit for the whole match**? (Countdown timers appear in the wireframes.)

---

## 14. Cross-cutting rules

| Rule | Detail |
|---|---|
| Teams | Blue and Red, minimum 3 each (wireframe) |
| Powers | Web, Sticky Trap, Shield, all usable until the end, including in the boat stage |
| Power validity | 2 minutes from collection, then they disable |
| Teamwork | Lever holder, pressure plate, rope rescue, map sharing, all hands on treasure |
| Win condition | First team to open the treasure |
| Stage rule | A team finishes each stage before it gets access to the next |

---

## 15. Open questions and risks (summary)

1. **Lobby screen is missing**, which you asked to be fixed.
2. **Web duration:** 60 seconds (spoken) vs 3 seconds (wireframe).
3. **Boat repair:** click-to-fix (spoken) vs find, carry, fit in order (wireframe).
4. **Lever and "four"** at `00:03:49` is unclear.
5. **Treasure contest:** what happens when the opponent arrives is **not explained**.
6. **Team size:** 3 per team is the wireframe minimum, with no maximum. Clue pieces assume 3 players.
7. **Chat or voice** for sharing map clues is not defined.
8. **Controls settings screen** was not covered in the audio.
9. The last part of the recording (`00:10:18` onward) is an **unrelated side conversation** and was ignored.

> **Note:** the repository's current README describes a different game ("The Great Secret Unlock"). If ABS Treasure Hunt is a new game, the implementation does not exist yet. These screens are only in the design folder.

---

## 16. Updates applied to the screens and wireframes (meeting is the source of truth)

| Item | Decision taken from the meeting | Where it was applied |
|---|---|---|
| Missing lobby screen | Added the player side of the lobby: **00a Player Join** (invite link + username) and **00b Player Lobby** (waiting for the host to start) | New files `1-screen-00a-player-join-username.svg`, `1-screen-00b-player-waiting-lobby.svg`; all-screens viewer rebuilt (14 screens) |
| Web duration | **About 60 s** (screens said "WEBBED 3s") | Screens 02, 06, 07 now show "WEBBED 60s"; both sunbursts updated |
| Shield duration | **About 60 s** | Screens 02, 06, 07 show "SHIELDED 60s"; both sunbursts updated |
| Lever on the bridge | Holding the lever keeps the bridge up **about 60 s** | Screen 03 label "HOLD LEVER · 60s"; sunbursts already said ~60 s |
| Boat repair | **Click a hidden part and it is fixed automatically** (no carrying); boat boarding is automatic; the boat sails itself | Screen 07 panel text "FIND · CLICK · AUTO-FIX"; both sunbursts updated |
| Victory | First team to open the treasure wins, **the other team loses** | Stage 7 pop-up in sunburst 1 |

**Still open (not covered in the recording):** what happens when the rival team reaches the treasure while the first team is unlocking it; the meaning of "four" at `00:03:49` (lever); whether the map clues use chat or voice; the Sticky Trap duration.
