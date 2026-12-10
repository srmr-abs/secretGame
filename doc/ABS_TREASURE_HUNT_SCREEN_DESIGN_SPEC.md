# ABS Treasure Hunt: Detailed Screen Design Spec

**Source:** the 14 wireframes in `design/wireframes/finalGameFlowchart/` (`1-screen-00…` to `11-screen-10…`) and the two final sunburst flowcharts in `finalWireframes/`.
**Related docs:** `doc/ABS_TREASURE_HUNT_SCREENS_UNDERSTANDING.md` (meeting notes), `doc/ABS_TREASURE_HUNT_GAPS_AND_LOOPHOLES.md` (open problems).

**How to read this document**
- **Wireframe** = something visible in the screen image or its labels.
- **Rule** = taken from the final sunburst flowcharts (match-wide rules and stage steps).
- **Inferred** = my reading of how it should behave; the wireframe is silent. These are design proposals, not decisions.
- **Open** = a question that needs your decision.

---

## 0. The whole game in one page

Two teams (Blue, Red) of 3 players each race through 7 stages on one island. The first team whose crew reaches the treasure and opens it wins. The other team loses.

| Phase | Screen | Who is on it |
|---|---|---|
| Setup | S0 Host Lobby, S0a Player Join, S0b Player Lobby | Host / each player |
| Race | S1 Island Drop (+ S1a Controls Settings) | Everyone |
| Race | S2 Forest Power-Ups | Everyone |
| Race | S3 Vanishing Bridge | Each team in its own lane |
| Race | S4 Fragmented Map Clues | Each team privately |
| Race | S5 Cave Maze | Both teams, same maze, one shared exit |
| Race | S6 Floating Stones | Both teams, same river |
| Race | S7 Boat + Treasure (S7a Hands Unlock, S7b Treasure Opens) | Each team, then the treasure island |
| End | S8 Victory / Match Lost | Everyone |

### Match-wide rules that apply on every race screen
1. **Race:** the first team to open the treasure wins. Both teams' progress is always visible in the top bar.
2. **Powers (Web, Shield, Sticky Trap):** collected at any time, must be **used within 2 minutes** or they expire. Collect again to reuse.
3. **Team size:** a match needs **3 per team to start**. A team may play on with 2 if someone drops.
4. **Reconnect:** a disconnected player is **frozen and invulnerable for 60 s**. Only their own team sees the reconnect timer. After 60 s the crew adapts to fewer players.
5. **Elimination:** if a crew has **fewer than 2 active players** when the reconnect timer ends, that team loses and the rival wins.
6. **Treasure:** **every active teammate** must reach the treasure and touch it.

---

## 1. Shared HUD (top bar) used on S1 to S7b

Every race screen shares the same top bar. It is described once here and referred to below.

```
+--------------------------------------------------------------------------------+
| (chest) RACE TO THE TREASURE                                  [Web][Shield][Trap] (gear)
|         [===blue====o====red==o==.. . .  (chest)]  STAGE 3/7                      |
| [STAGE 3 · VANISHING BRIDGE]   [centre hint pill]                                |
+--------------------------------------------------------------------------------+
```

| Element | What it shows | Player interaction |
|---|---|---|
| Gold chest badge (top-left) | Game emblem | None (Open: could open a pause or info menu) |
| Race progress track | One long bar with 7 dots (one per stage) and a treasure chest at the end. A **blue marker** and a **red marker** show where each team is. | Read only. Players watch the rival marker to decide how aggressively to use powers. |
| "STAGE n/7" | Current stage of the viewing player's team | Read only |
| Stage title pill (under the bar, left) | e.g. "STAGE 3 · VANISHING BRIDGE" | Read only |
| Hint pill (under the bar, centre) | Short instruction when needed, e.g. "COLLECT A POWER · USE IT WITHIN 2 MIN OR IT FADES" | Read only |
| Power tray (top-right) | Three slots: **Web**, **Shield**, **Sticky Trap** | See below |
| Settings gear (top-right) | Opens S1a Controls Settings | Click or tap |

**Power slot states**

| State | Look | Meaning |
|---|---|---|
| Empty | Dim icon, dashed border, label "EMPTY" | Nothing collected |
| Held | Bright icon, gold border, countdown (for example "1:48") | Collected; counts down from 2:00; must be used before 0:00 |
| Expired | Red dashed border, label "EXPIRED" (seen on S7) | The 2 minutes ran out; the player must collect a new one |

**Using a power:** press the key (`1` Web, `2` Shield, `3` Sticky Trap) or the on-screen button. The slot goes back to EMPTY after use. *Inferred:* one slot per power type, so a player may hold one of each at the same time (S3 shows all three held).

**Status tags above characters** (seen on several screens): `WEBBED 60s`, `SHIELDED 60s`, `SLOWED`, `BLOCKED`, `SWIMMING`, plus a name tag in the team colour (blue tag for Blue, red tag for Red).

---

# PART A. MATCH SETUP

## S0. Host Lobby (Game Start Page)
**File:** `1-screen-00-admin-create-match-shares-codes.svg` · **Audience:** the host only

### Purpose
The host creates the match, shares one invite link, watches players arrive and presses **SET SAIL** when both crews are ready.

### Screen layout
- **Background:** sunset sea with a glowing sun, sailboats, clouds and a small treasure-chest island in the centre. Blue island at bottom-left, Red island at bottom-right.
- **Top-left:** pill "👑 HOST" (shows the user's role).
- **Top-right:** round **X** close button.
- **Top-centre:** logo "ABS TREASURE HUNT", subtitle "TWO TEAMS · ONE ISLAND · BEAT THE SUNSET".
- **Below the logo:**
  - Wooden sign "INVITE LINK · ONE LINK FOR EVERYONE" with the link `th.game/7K2Q`.
  - Yellow **COPY LINK** button.
  - Settings strip: **PER TEAM − 3 +** stepper, small caption "MIN 3 TO START", and three small power icons (Web, Shield, Sticky Trap).
- **Left island (Blue):** blue flag "BLUE", three player slots (Asha, Ravi, and an empty "?  waiting…" slot), badge **CREW 2/3**, arrow tag "SWIPE TO JOIN RED".
- **Right island (Red):** red flag "RED", slots (Kiran, two "waiting…"), badge **CREW 1/3**, arrow tag "SWIPE TO JOIN BLUE".
- **Centre:** locked treasure chest between two palms. Above it the strip "← AFTER JOINING, SWIPE TO SWITCH TEAM →".
- **Bottom-centre:** status text "WAITING FOR BOTH CREWS · MIN 3 EACH" and the big grey **🔒 SET SAIL** button (disabled).

### How the host interacts
| Action | Result |
|---|---|
| Click **COPY LINK** | Invite link is copied. Button should briefly show "COPIED" (inferred). |
| Share the link (chat, message) outside the game | Players open it and land on S0a |
| Use **− / +** on PER TEAM | Changes team size. The minimum shown is 3. (Open: maximum value not shown.) |
| Watch the crew panels | Slots fill in real time as players join; empty slots show a faded silhouette with "?" and "waiting…" |
| Click **SET SAIL** | Only works when **both crews have at least 3**. Starts the match: all players drop together into S1. |
| Click **X** | Leaves or cancels the lobby (inferred: asks to confirm because it ends the match for everyone). |

### States
| State | What the screen shows |
|---|---|
| Waiting (as in the wireframe) | SET SAIL is grey with a lock icon; the status line says what is missing |
| Ready | Both badges show 3/3 (or more), the lock opens, SET SAIL turns gold and pulses, status line changes to e.g. "BOTH CREWS READY" (inferred) |
| Player leaves | Their slot returns to "waiting…" and the badge count drops |

### Notes / open questions
- The host is **not listed in a crew** in the wireframe. Is the host a non-playing admin, or can the host also play? (Open.)
- The three power icons next to the stepper are unexplained. They look like "powers enabled in this match" (Inferred). Are they toggles? (Open.)
- Can the host move or kick a player? Not shown.

---

## S0a. Player Join (Invite Link + Username)
**File:** `1-screen-00a-player-join-username.svg` · **Audience:** each player, first time

### Purpose
A player who opened the invite link enters a username and joins the lobby. **No password.**

### Screen layout
- Same sunset sea background and logo as S0.
- **Top-left:** pill "👤 PLAYER".
- **Centre card (dark purple, gold border):**
  - Heading **JOIN THE HUNT**
  - Small label "YOU WERE INVITED WITH THIS LINK" and a wooden bar showing `th.game/7K2Q` (read only)
  - Label "ENTER YOUR USERNAME" and a text field with a person icon (example text "Asha", cursor visible)
  - Big yellow **JOIN GAME** button
  - Footer text "THEN WAIT IN THE LOBBY UNTIL THE HOST STARTS"
- **Below the card:** strip "← AFTER JOINING, SWIPE TO SWITCH TEAM →" and the small chest island.

### How the player interacts
1. Player opens the invite link (the link is pre-filled and cannot be edited).
2. Taps the username field and types a name.
3. Taps **JOIN GAME**.
4. The screen changes to S0b and the player appears in a crew panel.

### Rules and states (inferred)
- Username must be non-empty, with a sensible max length (Open: 12 to 16 characters).
- Duplicate names in the same match are rejected with a short message, or a number is appended.
- Invalid or expired link: show "This match is not available" with no join button.
- Match full or already started: show "Match already started" (Open: can late players spectate?).
- Join button is disabled while the field is empty.

### Open
- Which team does a new player start in? The wireframe shows "swipe to switch team" only after joining. Proposal: auto-assign to the team with fewer players.

---

## S0b. Player Lobby (Waiting for the Host)
**File:** `1-screen-00b-player-waiting-lobby.svg` · **Audience:** every joined player

### Purpose
The player sees who is on each team, can change their own team, and waits for the host to start.

### Screen layout
- Top-left pill "👤 PLAYER · ASHA" (own username). Top-right **X** (leave).
- Wooden sign: "YOU'RE IN · PLAYER LOBBY / **WAITING FOR THE HOST TO START**".
- Pill: "WHEN THE HOST STARTS, EVERYONE DROPS ONTO THE ISLAND TOGETHER".
- Blue island: Asha **(you)** highlighted in gold, Ravi, one empty slot, **CREW 2/3**.
- Red island: Kiran and two empty slots, **CREW 1/3**.
- Centre: chest island with the swipe hint strip.
- Bottom: status "WAITING FOR BOTH CREWS · MIN 3 EACH" and a grey button **"● ● ● WAITING FOR HOST…"** (animated dots, not clickable).

### How the player interacts
| Action | Result |
|---|---|
| **Swipe toward the other team's side** (left/right), or tap the "SWIPE TO JOIN RED / BLUE" tag | The player's character moves to the other island and the crew counts update for everyone. |
| Wait | Watch teammates and rivals arrive in real time |
| Click **X** | Leaves the lobby (slot frees up) |
| Host presses SET SAIL | All players are taken to S1 together |

### Rules (inferred)
- A swap is blocked if the target team is full.
- Players cannot switch teams after the match starts.
- Swipe on desktop = drag with the mouse, or click the arrow tags.
- Disconnects in the lobby simply remove the player (the 60 s reconnect rule is for the race).

---

# PART B. THE RACE

## S1. Island Drop + Race Start
**File:** `2-screen-01-island-drop-sunset-race.svg`  ·  **Stage 1/7**

### Purpose
Players land on the island and get oriented. Nothing is solved here. It is the start of the race and the point where players learn the controls and see the first power-ups.

### Screen layout
- **Top bar:** shared HUD (progress markers still at the start; all three power slots show "EMPTY").
- **Stage title:** "STAGE 1 · ISLAND DROP".
- **Island (full screen, top-down 3/4 view):** green forest in the middle surrounded by sand, shallow water and sea. Pine and round trees, a pond with a duck, a stone archway with a gold ✕ (a gate that is closed for now) at the top-centre, rocks, crabs, seagulls, a sailboat, buoys.
- **Blue start (left):** blue flags, glowing landing circle, label "BLUE TEAM · START", three blue characters **Asha, Meera, Ravi** (name tags blue).
- **Red start (right):** red flags, glowing landing circle, label "RED TEAM · START", three red characters **Kiran, Dev, Zoya**.
- **Two paths** lead up into the forest, with yellow chevrons and signs **"FOREST ▲"** (one per team).
- **Power pickups already on the island:** **WEB** (left), **SHIELD** (centre), **STICKY TRAP** (right), each on a stone pad with the tag "⏱ USE IN 2:00".

### How players interact
| Action | Result |
|---|---|
| Move (← →, or the on-screen stick) | Character walks on the island |
| Jump (Space / jump button) | Hop over small obstacles |
| Open Settings (gear) | Goes to S1a to choose controls |
| Walk onto a power pad | Picks up the power (collected into the top-right slot, 2:00 countdown starts) |
| Walk along the path toward the "FOREST ▲" sign | Enters S2 |

### What the player should feel
- Clear separation: your team starts on **your own side** (the screen should highlight your team's start circle).
- Rivals are visible across the island from the first second. The race starts when **both teams have entered the forest** (rule).

### Notes
- Rule: a player who disconnects at this stage is frozen and invulnerable for 0 to 60 s, with the team-only reconnect timer.
- Open: is there a countdown ("3, 2, 1, GO") before movement unlocks? The title says "Race Start" but no countdown is drawn. Proposal: a 3 second countdown over the landing circles.
- Open: the wireframe puts power pickups already on the island at Stage 1, while the sunburst puts power collection in Stage 2. Both are consistent if the pickups continue into the forest.

---

## S1a. Control Settings
**File:** `2-screen-01a-controls-settings.svg`  ·  opened from the gear icon

### Purpose
Each player picks how they control their character: keyboard or on-screen buttons.

### Screen layout
- **Top bar (dark):** round **← back** button, title "STAGE 1 · SETTINGS", gear icon on the right.
- **Heading:** "CHOOSE YOUR CONTROLS", subtitle "Choose a style; keyboard keys and on-screen button icons are shown below."
- **Two large cards side by side:**

| Action | KEYBOARD CONTROLS (left, radio unselected) | ON-SCREEN CONTROLS (right, radio selected, badge "ACTIVE MODE") |
|---|---|---|
| Move left / right | ← → | Joystick/slider icon |
| Jump | SPACE | Up-arrow button |
| Climb | C | Ladder button |
| Web | 1 | Web icon button |
| Shield | 2 | Shield icon button |
| Sticky Trap | 3 | Green slime icon button |
| Rescue | R | Ring ⊗ icon button |

- **Footer:** text "Choose a mode, then use its matching controls during the race." and a yellow **APPLY** button (bottom-right).

### How the player interacts
1. Click or tap one of the two cards (or its radio button). The selected card gets a bright border and the "ACTIVE MODE" badge.
2. Read the mapping table in the card.
3. Click **APPLY**. The choice is saved and the game returns to the race.
4. **← back** returns without saving (inferred).

### Rules (inferred)
- Default: keyboard on desktop, on-screen on touch devices.
- The choice is personal (per player), saved on this device, and can be changed at any time during the race.
- The game is paused for nobody: opening settings does **not** stop the race clock, so the screen should be quick to use (Open: confirm).
- On-screen mode shows the buttons as an overlay on the game screen (stick at bottom-left, action buttons at bottom-right).

---

## S2. Forest Power-Ups
**File:** `3-screen-02-forest-power-ups.svg`  ·  **Stage 2/7**

### Purpose
Players run through the forest, collect powers, and start using them against the rival team. This is where interference between the teams begins.

### Screen layout
- **Top bar:** HUD. Here the Web slot shows **1:58** (held), Shield and Trap show EMPTY. Both progress markers have moved forward.
- **Stage title:** "STAGE 2 · FOREST POWER-UPS". **Hint pill:** "COLLECT A POWER · USE IT WITHIN 2 MIN OR IT FADES".
- **Map:** two dirt paths winding through dense forest. Blue path above, red path below, merging in the middle.
- **Starts:** "BLUE START" flag (top-left), "RED START" flag (bottom-left).
- **Power pads (glowing):** **WEB**, **SHIELD**, **STICKY TRAP**. A floating "+ WEB" pop-up shows a power was just collected.
- **Characters:** Blue Asha, Ravi, Meera; Red Kiran, Zoya, Dev.
- **Live effects shown:**
  - Ravi inside a blue bubble **"SHIELDED 60s"**.
  - Dev wrapped in a web **"WEBBED 60s"** (a web was thrown from Meera, shown as a dashed line).
  - Kiran stuck in green slime **"SLOWED"**.
- **Exits (right side):** wooden sign "BRIDGE AREA ▶" and two team gates: **"BLUE ONLY ▶"** (top) with a blue ✕ barrier and **"RED ONLY ▶"** (bottom) with a red barrier.

### How players interact
| Action | Result |
|---|---|
| Walk onto a pad | Collect that power; it appears in the top-right slot with a 2:00 timer. "+ WEB" pop-up confirms it. |
| Press **1 / 2 / 3** (or tap the button) | Use Web / Shield / Sticky Trap |
| **Web** (aim at a rival) | Rival is frozen for about 60 s (webbed, cannot move) |
| **Shield** (self) | Blue bubble for about 60 s; blocks incoming Web and Sticky Trap |
| **Sticky Trap** | Leaves a slime patch; rivals that walk in are slowed (like a jelly patch) |
| Ignore a power for 2 min | It expires and the slot shows EXPIRED, then EMPTY |
| Go to your team's exit | Blue takes the top exit, Red takes the bottom exit, both toward the bridge |

### Teamwork
- Use a Shield on yourself (or when you are a target) and Web on a rival who is racing ahead.
- Help a slowed teammate by clearing the route; your own team is never harmed by your powers (inferred).

### Rules
- Powers can be collected and used **all match long**, not only here.
- A power used against a shielded player has **no effect** (Shield blocks both Web and Sticky Trap).
- Gates are team-locked: the wrong team cannot pass the "ONLY" gate.

### Open
- Max one power of each type at a time? (inferred yes)
- Do pads respawn, and after how long? Not shown.
- Sticky Trap duration and slow strength are not defined.
- Can you aim Web while moving? Needs an aiming rule (nearest rival in front, or click target).

---

## S3. Vanishing Bridge
**File:** `4-screen-03-vanishing-bridge.svg`  ·  **Stage 3/7**

### Purpose
The first real **teamwork** puzzle. A team must get everyone across a river on a bridge that keeps vanishing. One player must stay behind holding a lever.

### Screen layout
- **Top bar:** all three power slots held (Web 1:48, Shield 1:12, Trap 0:25). Progress markers are well into the track.
- **Stage title:** "STAGE 3 · VANISHING BRIDGE".
- **Two bridge lanes crossing a vertical river** (west bank on the left, east bank on the right):
  - **Upper lane = Blue**, signs "BLUE ONLY ▲". Blue flags at both ends.
  - **Lower lane = Red**, signs "RED ONLY ▼". Red flags at both ends.
  - Each lane has 3 wooden planks that are **broken** (loose pieces drifting). A label **"OPEN"** (green) appears over each lane while it is crossable. Plank gaps show white jump arcs.
- **West bank (start side):**
  - **Lever** (red knob) on a pad in each lane. Blue's holder (Asha) stands in a protective bubble with labels **"HOLD LEVER · 60s"** and **"FREE SHIELD"**.
  - Pickup pads: **Shield** and **Web** (blue side), Sticky Trap on the east bank.
  - Team barriers with ✕ icons so the other team cannot enter your lane.
- **East bank (far side):**
  - **Pressure plate** per lane. Blue's plate is green with "PRESSED" and Ravi standing on it. Red's plate is red with "FREE" (not yet pressed).
  - A wooden sign **"MAP CLUES ▶"** leading to Stage 4.
- **Ropes:** "ROPE" tokens (coiled rope icons) along each lane; Red's Zoya has fallen in the water with the label **"ROPE RESCUE"** and a ring being thrown.
- Other tags: Meera mid-jump on the blue bridge, Kiran on the red east end, Dev "BLOCKED" (a rival power blocked at the barrier).

### How the players interact (Blue team example)
| Step | Player | Action |
|---|---|---|
| 1 | One teammate (**lever holder**, Asha) | Walks onto the lever pad and **holds it**. A shield bubble forms ("FREE SHIELD") so rival Webs cannot drop them. |
| 2 | Lever holder | Stays put. While the lever is held the bridge **stays up for about 60 s** (still broken, with gaps) |
| 3 | The others (Meera, Ravi) | **Run and jump** across the gaps to the east bank |
| 4 | First player across (Ravi) | Stands on the **pressure plate**; label turns **PRESSED** |
| 5 | System | Lever is released: the holder is **free** and runs across |
| 6 | Whole team | Everyone reaches the east bank, takes the **"MAP CLUES ▶"** exit |

**With 2 active players:** one holds the lever, the other crosses and presses the plate.

### Falling and rescue
- Missing a jump drops the player into the river (shown with a swimming pose).
- A teammate who is across (or any teammate on a dry plank) presses **R (Rescue)** to throw a **rope ring** to the player. The faller is pulled back to the bank (inferred: the starting bank).
- Rivals **cannot use your lane**, and a rival standing at your barrier is shown "BLOCKED".

### Powers on this screen
- Rivals can still Web or slow your runners. Webbed players cannot move.
- The free Shield protects only the lever holder, so the team's lever cannot be dropped.
- Your own powers may also be used on rivals who are on their lane.

### Failure and edge cases
| Case | Expected behavior |
|---|---|
| Lever holder disconnects | Frozen and invulnerable 60 s; lever stays held (inferred). If they do not return, the team adapts. |
| Holder leaves the lever early | Bridge vanishes; runners on it fall (inferred) |
| 60 s runs out before anyone presses the plate | Bridge vanishes; restart the lever (inferred) |
| Player on the plate is webbed | Plate stays pressed while they stand on it (Open) |

### Open
- The meeting had an unclear remark about "four" (levers or players). The wireframe shows one lever and one plate per lane.
- Is Rope Rescue only for Stage 6, or here as well? The wireframe shows it here too.

---

## S4. Fragmented Map Clues
**File:** `5-screen-04-fragmented-map-clues.svg`  ·  **Stage 4/7**

### Purpose
A **communication puzzle.** The team has one map of the cave maze, cut into 3 pieces. Each player sees only their own piece, and only for a few seconds. They must talk to rebuild the route.

### Screen layout
- **Top bar:** HUD, markers further along.
- **Title pill** "STAGE 4 · FRAGMENTED MAP CLUES". **Banner:** "EACH PLAYER SEES ONLY THEIR OWN PIECE".
- **Background:** a forest clearing with a sandy area (a calm "planning" space).
- **Three map cards** (the wireframe shows them side by side to explain the idea; on a real screen **each player sees only their own card**):

| Card | Header | Content (hexagon map piece) |
|---|---|---|
| 1 | "Asha · MY PIECE 1/3" | Start marker (blue ring), a ✕ dead end, orange door marks, a dotted route going right and up. Two other slots are locked "?" |
| 2 | "Meera · MY PIECE 2/3" | Doors, a ✕ dead end, a torch, the route heading up |
| 3 | "Ravi · MY PIECE 3/3" | Route and doors at the top, a green ↑ **exit** marker, a ✕ |

- **Fade timer:** each card has a clock bar and the text **"FADES IN 5s"**. The bar drains; when empty the piece disappears.
- **Dotted arrows** between cards show clues passing along the team.
- **Characters and speech bubbles** under each card: Asha **"Start: go right"**, Meera **"Doors lead up"**, Ravi **"Exit at top!"**.
- **"SHARE CLUES"** tag marks the sharing zone (chat or voice).

### How players interact
1. The stage opens. Each player's own card is shown clearly; the other two slots are locked.
2. The 5 s bar starts. The player studies the piece (hex doors, ✕ dead ends, the route line).
3. The piece fades. The player now relies on memory.
4. Players **talk to each other** (voice, quick chat, or speech bubbles) and say what they saw: where the start is, which doors lead where, where the exit is.
5. The team agrees on one route and moves on to the cave (S5).

### Rules
- Piece shows: hex doors, dead ends (✕) and part of the route.
- **With 2 active players:** the map is re-split into 2 pieces.
- Remember the route from **your team's own maze entrance**.

### Open (also in the gaps doc)
- Is there a built-in chat/voice channel? The "SHARE CLUES" tag suggests so.
- Can a player re-view their piece (limited replays)?
- Is there a time limit on this stage before the cave opens? (The HUD only shows power timers.)
- What happens with more than 3 players per team?

---

## S5. Cave Maze
**File:** `6-screen-05-cave-maze.svg`  ·  **Stage 5/7**

### Purpose
Navigate a **hexagonal honeycomb maze** with doors and dead ends, using the clues from S4, while rivals are in the same cave. Both teams share **one exit**.

### Screen layout
- **Top bar:** HUD (all three powers held).
- **Title pill** "STAGE 5 · CAVE MAZE". Right side pills: **"VISION: SMALL"** and **"BLUE + RED VIEWS"**.
- **Scene:** dark purple cave, torches on the walls, glowing crystals, bats. Only the area around each player is lit; the rest is black (fog).
- **Hex cells** with wooden/gold **door** pieces between cells.
- **Landmarks:** stone arch **"EXIT"** at the top-centre (bright, daylight inside); blue start portal (left) and red start portal (right) at the bottom; **"DEAD END"** signs; direction signs (▶ and ↙).
- **Players:** Blue Asha (marked **YOU** with a dashed vision circle), Meera, Ravi (standing on a **green pad** holding a linked door open). Red Kiran, Dev (shielded, "BLOCKED"), Zoya (slowed in slime, "SLOWED").
- **Pickups:** Shield and Sticky Trap pads inside the maze.

### How players interact
| Action | Result |
|---|---|
| Move with the controls | Walk from hex to hex; walking into a closed door opens it (inferred) |
| Follow the shared clues | Choose the right doors; avoid dead ends |
| **Stand on a green pad** | Holds a linked door open for teammates (a role for the pad holder) |
| Pick up and use powers | Web a rival who is ahead, Shield yourself, drop a Sticky Trap in a corridor |
| Reach the **EXIT** arch | Leaves the maze and enters S6 at the river ENTRY |

### Vision rules
- **Your** vision radius is small (dashed circle around "YOU").
- **Rivals show only inside your vision range.** Teammates may be visible further away (inferred: shared team vision, which is the meaning of "BLUE + RED VIEWS" for the wireframe presentation).
- Hence the team must **call out** positions ("I'm at a dead end, go left!").

### Teamwork
- The pad holder is stuck on the pad; others pass through the door and come back (or the door stays open as long as the pad is held).
- All teammates should reach the exit and regroup before the river.

### Open
- Do doors open for both teams or only for the team that opened them?
- Is the maze layout the same every match or random?
- Can rivals block a door by standing in it?

---

## S6. Floating Stones
**File:** `7-screen-06-floating-stones.svg`  ·  **Stage 6/7**

### Purpose
Cross a river by jumping on stones that sink and rise. Timing, coordination and rescue.

### Screen layout
- **Top bar:** HUD (powers held).
- **Title pill** "STAGE 6 · FLOATING STONES".
- **Left bank:** cave mouth **"ENTRY"** with a **"START"** sign; Web and Sticky Trap pads, **RING** (rope ring) stations.
- **River (centre):** many grey stones of different sizes, dotted route lines between them, ripples where stones have **sunk** ("SUNK").
- **Right bank:** wooden **"DOCK"** gate and **"EXIT"** tag; a bridge plank to the dock; a Shield pad and more RING stations. A dotted red line down the right edge with **"NO SWIMMING TO EXIT"**.
- **Stone states shown:**
  - **"SINKING!"** (stone going under; red tag)
  - **"SUNK"** (only ripples)
  - **"CRACKING!"** (orange tag; weak stone, about to break when jumped on)
  - A stone with a player on it stays up.
- **Players:** Blue Asha (standing on a cracking stone), Meera (**SWIMMING**), Ravi (**SWIMMING**); Red Kiran (**WEBBED 60s**), Dev (**SHIELDED 60s**), Zoya (**SWIMMING**). Green **"CLIMB ▲"** tags mark stones a swimmer can climb onto.
- **Help panel (bottom-left):** "FELL IN? SWIM TO THE NEAREST STONE · CLIMB UP ONTO IT TO KEEP RACING · CAN'T SWIM STRAIGHT TO THE EXIT".

### How players interact
| Action | Result |
|---|---|
| Jump from stone to stone | Move across the river |
| Stand on a stone | It **stays up** while occupied; empty stones keep sinking and rising |
| Land on a cracking stone | It breaks; the player falls in |
| Fall in | **Swim** (move freely in water, slow) to the nearest stone and press **C (Climb)** to get on |
| Teammate on a RING station presses **R (Rescue)** | Throws a rope ring that pulls the swimmer to a **stone** (not to the exit) |
| Use powers | Web a rival mid-jump, Shield yourself, Sticky Trap a stone landing |
| Reach the **DOCK / EXIT** | Moves on to S7 |

### Rules
- **No swimming to the exit.** The exit side is fenced; a swimmer has to climb stones.
- A rope ring takes you to a stone, never to the finish.
- A teammate waiting on a stone can keep it from sinking for others (stone stays up when occupied).
- Regroup at the dock before S7.

### Open
- Can the player tell which stones are weak before jumping? (The "CRACKING!" tag appears after a hint; a visual crack texture beforehand is advised.)
- How many players can stand on one stone?
- Is there a penalty (time or push back) for falling in?

---

## S7. Boat + Treasure
**File:** `8-screen-07-boat-and-treasure.svg`  ·  **Stage 7/7**

### Purpose
Repair the team's damaged boat by finding hidden parts, board it, and sail to the treasure island. First boat to dock reaches the treasure first.

### Screen layout
- **Top bar:** HUD (the Shield slot shows **EXPIRED**, Web 1:30, Trap 0:40).
- **Title pill** "STAGE 7 · BOAT + TREASURE". Pill: **"VISION: SMALL"**.
- **Boat parts panel (top-left):** "BOAT PARTS 1/4 · HIDDEN". Four icons: plank (checked, found), oar, sail, wheel (dashed, not yet found). Caption **"FIND · CLICK · AUTO-FIX"**.
- **Left:** dock gate **"DOCK / ENTRY"**, dense shrubs (forest) hiding the parts, a broken red boat (Red's). A cursor/search area marked **"SEARCH"** and a **"ROTTEN"** log with a ✕ (a decoy part).
- **Centre water:** Blue's repaired boat **"BOAT READY ▶"** with Asha, Meera, Ravi on board, sailing toward the island.
- **Right:** treasure island with a chest, label **"HANDS 0/3"** over **"TREASURE"**, palms, coins. Power pads for Web, Sticky Trap, Shield float near the island.
- **Live effects:** Kiran **"WEBBED 60s"**, Zoya **"SLOWED"** (in slime), Dev **"SHIELDED 60s"**.

### How players interact
| Step | Action |
|---|---|
| 1 | Check the **parts panel** to see what is broken (plank, oar, sail, wheel) |
| 2 | Walk through the shrubs (vision is small, so search carefully) |
| 3 | **Click a hidden part** when found; it is **fixed on the boat automatically** (no carrying) |
| 4 | Parts counter goes 1/4 → 4/4; the boat becomes **"BOAT READY ▶"** |
| 5 | Walk into the boat's **boarding zone**; players board automatically |
| 6 | The boat **sails itself** to the treasure island (no input needed) |
| 7 | Powers still work, even on the boat |

### Rules
- Each team has its own damaged boat and its own hidden parts.
- A **ROTTEN** item is a decoy: clicking it does nothing useful (Open: any penalty?).
- First boat to dock reaches the treasure first.
- Opponent powers can still hit you at the dock and on the water.

### Open
- Must all teammates be aboard before the boat leaves, or does it leave on the first boarding?
- Do parts respawn if a rival clicks yours? (Presumably parts are per-team.)

---

## S7a. Treasure Hands Unlock
**File:** `9-screen-08-treasure-hands-unlock.svg`  ·  **Stage 7/7 (treasure phase)**

### Purpose
The final team action. All active players touch the treasure at the same time to unlock it.

### Screen layout
- **Top bar:** HUD; the blue marker is at the chest end of the track.
- **Title pill** "STAGE 7 · TREASURE UNLOCK".
- **Scene:** the treasure island, sand ring around a large locked chest with a glowing green circle on the padlock.
- **Labels over the chest:** **"HANDS 3/3"** (green) and **"UNLOCKING…"** (brown).
- **Characters:** Asha, Meera and Ravi each stretch a hand to the chest with a gold ring at their fingertips.
- **Rival warning:** a red-white boat in the top-right corner labelled **"RIVALS CLOSE"**.

### How players interact
1. Each player walks to the chest and **touches it** (move into it or press an action key; Inferred: automatic on contact).
2. The counter updates: HANDS 1/3, 2/3, 3/3.
3. While the counter is full, an **unlock bar** fills: **5 s** for 3 players, **7 s** for 2.
4. If someone moves away or is hit (for example by Web) the counter drops and the unlock resets (Inferred).
5. When the bar is full, the chest opens (S7b).

### Tension and teamwork
- "RIVALS CLOSE" warns that the other crew is nearly here; they can Web your hand-holders to break the unlock.
- Use Shield on teammates before touching.

### Open (not defined in the meeting)
- What exactly happens if the rival arrives while you are unlocking? Can they interrupt, or contest the chest?

---

## S7b. Treasure Opens
**File:** `10-screen-09-treasure-opens.svg`  ·  **Stage 7/7**

### Purpose
A short reward moment before the result.

### Screen layout
- **Top bar:** HUD with the final countdowns (Web 0:58, Shield 0:33, Trap 0:12). Red marker is just before the chest.
- **Banner:** orange **"TREASURE OPENED!"**.
- **Rewards panel (top-right):** coin icon **× 1,250** and diamond icon **× 12 DIAMONDS**.
- **Scene:** the chest open with a golden glow, coins and gems (blue, green, pink, white) bursting out and falling, sparkles. Asha, Meera, Ravi cheer with raised arms.

### How players interact
- Mostly **no input.** It is an animation of about 3 to 5 seconds (inferred).
- Coins and diamonds count up in the rewards panel.
- The screen moves automatically to S8.

---

# PART C. THE END

## S8. Victory / Match Lost
**File:** `11-screen-10-victory.svg`

### Purpose
Announce the result, show the rewards, and let players leave or play again.

### Screen layout (winner's view, Team Blue)
- **Top bar:** reduced HUD (chest emblem, race progress, "STAGE 7/7").
- **Banner:** large blue ribbon **"VICTORY!"**, subtitle pill **"BLUE TEAM OPENED THE TREASURE FIRST"**.
- **Side cards:** left, red card **"RED TEAM · MATCH LOST"**; right, blue card **"BLUE TEAM · VICTORY · 2 OF 3"**.
- **Centre:** golden trophy above a gold podium **"TEAM BLUE"** with the three winners (Asha, Meera, Ravi) cheering, confetti, an open treasure chest on each side.
- **Bottom bar:**
  - Left: "WINNER / **TEAM BLUE · 2 OF 3**"
  - Centre: **🪙 1,250** and **💎 12**
  - Right: orange **PLAY AGAIN** and grey outlined **BACK TO LOBBY** buttons

### The losing team's version (inferred from "MATCH LOST")
- Banner reads **"MATCH LOST"** in red/grey, with the line "RED TEAM did not open the treasure first" (or the equivalent for the reason: rival opened first / fewer than 2 players left).
- No confetti; the trophy goes to the other team's podium.
- Reward area shows what the losing team earns (Open: zero or a consolation amount).

### How players interact
| Action | Result |
|---|---|
| **PLAY AGAIN** | Starts a rematch with the same players (inferred: back to the lobby with teams kept, host starts again) |
| **BACK TO LOBBY** | Returns to the player lobby (S0b) or to the host lobby (S0) |
| Close / leave | Leaves the match |

### Ways a match ends
| Outcome | Winner | Loser |
|---|---|---|
| A crew with at least 2 active players opens the treasure first | That team | The other team |
| The reconnect timer ends and a crew has fewer than 2 active players | The rival team | That team |

### Open
- **"2 OF 3"** appears twice on the winner screen. It may mean "2 of 3 players present" (a reduced crew) or "2 of 3 stars". It needs to be defined.
- Do the losers keep any coins?
- Does the host get a different button ("PLAY AGAIN" for the host only)?

---

# PART D. QUICK REFERENCE

## Controls (S1a)
| Action | Keyboard | On-screen |
|---|---|---|
| Move | ← → | Stick / slider |
| Jump | Space | ↑ button |
| Climb | C | Ladder button |
| Web | 1 | Web icon |
| Shield | 2 | Shield icon |
| Sticky Trap | 3 | Slime icon |
| Rescue | R | Ring icon |

## What each stage asks of the team
| Stage | Solo skill | Team skill | Rival interaction |
|---|---|---|---|
| S1 Island Drop | Move, pick controls | Stay together | Rivals are visible |
| S2 Forest Power-Ups | Collect and use powers | Protect the fast runner | First Web / Shield / Trap fights |
| S3 Vanishing Bridge | Jump gaps | One holds the lever, one presses the plate | Rivals cannot enter your lane; powers can still slow you |
| S4 Map Clues | Memory | Talk and combine 3 pieces | None |
| S5 Cave Maze | Navigate in the dark | Call out routes, hold the green pad | Rivals visible only in vision range |
| S6 Floating Stones | Timing, jumps | Rope rescue, keep stones up | Powers mid-crossing |
| S7 Boat + Treasure | Search, click parts | Everyone touches the chest | Race for the dock; break the rival's unlock |
| S8 Result | | | |

## Screen-to-screen flow
```
S0 Host Lobby ──(link)──> S0a Join ──> S0b Player Lobby
        │                                   │
        └──────────── SET SAIL ─────────────┘
                         ▼
 S1 Island Drop ⇄ S1a Settings
                         ▼
 S2 Forest ▶ S3 Bridge ▶ S4 Map Clues ▶ S5 Cave Maze ▶ S6 Floating Stones
                         ▼
 S7 Boat + Treasure ▶ S7a Hands Unlock ▶ S7b Treasure Opens ▶ S8 Victory / Match Lost
                                                                    │
                                              PLAY AGAIN / BACK TO LOBBY ──> S0 / S0b
```

## Top decisions needed before build
1. Is the host a playing member or only an admin? (S0)
2. Maximum team size, and what clue pieces do with more than 3 players. (S0, S4)
3. Voice or text chat for clue sharing, and whether a piece can be re-viewed. (S4)
4. What the rival can do when they reach the treasure during an unlock. (S7a)
5. Meaning of "2 OF 3" on the result screen, and whether the losing team earns anything. (S8)
6. Sticky Trap duration, power pad respawn, and aiming rules for Web. (S2)
