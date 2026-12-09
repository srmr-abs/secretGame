# ABS Treasure Hunt: Beginner-Friendly Readiness Guide (Phase 1 = All 7 Stages, Basic Version)

**Date:** 2026-12-08
**Who this is for:** Someone with no game-development experience who has not played many games.
**Original (technical) document:** `doc/ONE_SHOT_READINESS_ANALYSIS.md`. Every point in it is explained here in simple terms. The original is unchanged.
**Tamil version:** `doc/ONE_SHOT_READINESS_ANALYSIS_FRESHER.md`

> **How to read this document**
> 1. Read **Section 0** (the phase plan) first. It is the foundation.
> 2. Read **Section 1 (what the game is)** and **Section 2 (glossary)**. Come back to the glossary whenever a word is new.
> 3. **Section 4** matters most for you. It lists what to decide for Phase 1, with a simple default for each decision.
> 4. **Section 5** is the list of Phase 2, 3 and 4 improvements.

---

## Section 0: The phase plan

### What is a phase?

| Phase | Goal | Simple explanation |
|---|---|---|
| **Phase 1** | **The whole game, basic version** | From Lobby to Victory, **all 7 stages** must work, without polish, sound or deep rules. The goal is "a team can play from start to finish". |
| **Phase 2** | **Game feel / polish** | The game should feel good to play: art, animation, sound, mobile. |
| **Phase 3** | **Fairness and robustness** | Handle lag, cheating, disconnects and bigger teams properly. |
| **Phase 4** | **Engagement** | Features that make players come back: rematch, profiles, new maps. |

### What is in Phase 1 (at a glance)

| Area | In Phase 1 ✅ (basic) | Later ⏭️ |
|---|---|---|
| Lobby | Create, invite link, join, name, team, Start, host handoff, error messages | Swipe-to-switch, nicer animations |
| Stages | **All 7 stages**, in simple form | Deeper rules, new variations |
| Movement | Top-down, 4-direction walking. No separate Jump/Climb/Swim rules. Those happen naturally through stage design. | Real jump arc, swim animation |
| Power-ups | Web, Shield, Sticky Trap (simple rules) | Deeper interactions, new power-ups |
| Multiplayer | Server authoritative, 2 teams, real-time | Lag compensation, stronger anti-cheat |
| Disconnect | 60 s freeze, recovery by token, reduced-crew rule | Nicer overlays, late-return scale-up |
| Team talk (Stage 4) | Simple team text chat | Quick phrases, voice |
| Ending | Treasure unlock → Victory screen → Back to Lobby | Play Again vote, loser screen, stats |
| Device | Laptop/desktop browser + keyboard | Mobile / touch |
| Art / Audio | Placeholder (coloured shapes), no audio | Final art, music, sound effects |

> **Core principle:** In Phase 1, take **one simple rule per stage**. Do not solve every edge case now. The goal is "can we get from start to end?"

---

## Section 1: What is this game? (in simple words)

This is a **treasure-hunt race between 2 teams (Blue vs Red)**. Each team has 2 to 3 players. The first team to finish all 7 stages and open the treasure wins.

### The 7 stages in brief

| Stage | What happens (simple) | Who is together |
|---|---|---|
| 1 | The start. Pick up power-ups and walk on. | Both teams in the same place |
| 2 | Gates and obstacles. Teammates must open them together. | Same place |
| 3 | A bridge. One player holds a lever, the others cross. A fallen player must be rescued. | A separate lane per team |
| 4 | Each player gets one piece of a map. The team talks to join the pieces and find the route. | A separate map per team |
| 5 | A maze (cave) seen from above. Doors and dead ends. | Separate entrances that merge later |
| 6 | Walk across floating stones in water. Stones crack and sink. | One shared field |
| 7 | Repair the boat, get the treasure, open it. | Shared water, one treasure |

**What makes the game special:** every stage **needs teamwork**, and you can **slow the rival team with power-ups**.

---

## Section 2: Glossary (new words explained)

### Game design words

| Word | Meaning | Simple example |
|---|---|---|
| **Top-down view** | Camera looks down from above | Like looking at a map. The character walks in all 4 directions. |
| **Side-scroller** | Camera looks from the side. Left/right only. | Like Mario. You can jump. |
| **3/4 view** | Slightly tilted top-down view | Many RPG games |
| **HUD** | Information always visible on screen | Like a cricket scoreboard |
| **Power-up** | An item that gives a temporary special ability | Web, Shield |
| **Cooldown** | Wait time before you can use an ability again | Next Web only after 5 seconds |
| **Spawn point** | Where a player or item appears | Where you stand at the start of the game |
| **Respawn** | Appearing again | Reappearing at the start after you fall |
| **Collider** | An invisible boundary meaning "this is a wall" | You cannot walk through a wall |
| **Friendly fire** | You can hurt your own team | Your Web also hits your teammate |
| **Fog of war** | Anything outside your sight range is hidden | In the cave you only see a short distance |
| **Vision range** | How far a player can see | "SMALL" = a small circle |
| **Stalemate / deadlock** | A state where nobody can progress | The map is forgotten and both teams are stuck |
| **Balance** | No team or ability is unfairly strong | |
| **Interact key** | One common button for picking up, holding a lever, etc. | `E` |
| **Lever** | A handle that opens something while held | Stage 3 bridge |
| **Pressure plate** | A floor pad that triggers something when stood on | Stage 3 |
| **Lane** | A path that belongs to one team only | Blue lane, Red lane |
| **Hex grid** | A map made of six-sided shapes | Stage 4/5 maps |
| **Tile map** | A map built from small squares | Like graph paper |

### Technical words

| Word | Meaning | Simple example |
|---|---|---|
| **Multiplayer** | Many people on different computers play one game | |
| **Real-time** | Everything happens immediately | Like football, not chess |
| **Server** | The central referee computer connecting all players | Like an umpire in cricket |
| **Client** | Each player's browser | |
| **Server authoritative** | The server decides what is true. Clients only send requests. | A client cannot just say "I took the treasure". |
| **Anti-cheat** | Preventing cheating | Hacking the browser to see hidden data |
| **WebSocket / Socket.IO** | A connection between server and browser that stays open | Like a phone call, not an SMS |
| **Tick rate** | How many times per second the server updates the game | 20 ticks = 20 updates per second |
| **Latency / lag** | Delay for information to travel | |
| **Protocol** | The language and rules the server and client use to talk | "MOVE x=5 y=3" |
| **Phaser** | A tool for drawing 2D games in the browser | |
| **Deployment / hosting** | Where the game runs on the internet | A WebSocket game does not run well on Vercel |
| **Placeholder art** | Temporary simple graphics | A square first, nicer art later |
| **Acceptance criteria** | A test sentence proving "this is done" | |
| **Milestone** | Building in small chunks | |

---

## Section 3: Verdict (short)

**Asking an AI to build the whole game in one prompt is not safe right now.** Only about 55 to 60% of what it needs is ready.

**Good already:** how the screens look, the 7-stage order, the lobby rules, the disconnect rules.

**Missing (an AI cannot guess these):**
1. How the game moves (camera, movement, numbers)
2. How the multiplayer works
3. The documents contradict each other (especially Stages 5 and 7)

**The fix:** because all 7 stages are in Phase 1, **we must decide one simple answer for every stage now** (Section 4). Then **build in milestones** (Section 6). Do not ask for Phase 1 in a single prompt.

### Readiness scorecard (simple language)

| Area | Status | Meaning |
|---|---|---|
| Screens, visual design | 🟢 Good | 12 clear screens |
| 7-stage flow, win rule | 🟢 Good | |
| Lobby, team rules | 🟢 Good | |
| Disconnect rules | 🟡 Fair | Written only for 3-player teams |
| Power-ups | 🟡 Half | Numbers missing |
| Stage 3–7 rules | 🟠 Weak | Many contradictions |
| Movement, controls | 🔴 Missing | Controls do not match the camera |
| Level data | 🔴 Missing | Only pictures exist |
| Multiplayer tech plan | 🔴 Missing | |
| Art, audio | 🔴 Missing | Placeholder in Phase 1 |
| "Done" tests | 🔴 Missing | Written in Section 4.4 |
| Repo cleanliness | 🟠 Risky | Code from an older game is mixed in |

---

## Section 4: Decisions needed for Phase 1

> **Key idea:** For each confusion I give a **simple default**. If you say "OK", we take it. After Phase 1 works, we can change it in Phase 2+.
>
> ⚠️ My sources for Stage 2–7 details: the edge-cases document, the sunburst flows and the screen text. The defaults are **my simplifications**. Tell me if one is different from your intent.

### 4.1 Decisions common to all stages

#### ① Camera and movement (G1, C8)
- **Problem:** The controls list "left/right, jump, climb" (like a side-scroller), but the screens are top-down.
- **Simple default:** **Every stage is top-down.** Walk in 4 directions (W A S D / arrow keys). **No separate Jump/Climb button.** Stepping onto a stone or a bridge is just walking.
- **Numbers:** Walk speed about 200 px/s. Players do not block each other.

#### ② Interact key (G2)
- **Simple default:** One button, **`E`**. Picking up items is **automatic**. `E` is used for the lever, the treasure and fitting boat parts. Web = `Q`, Shield = `R`, Sticky Trap = `F`, re-view the Stage 4 map = `M`, Chat = `Enter`. (Suggestion only.)

#### ③ Tech stack and hosting (G4)
- **Simple default:**
  - Drawing the game: **Phaser** (can live inside React)
  - Server: **Node.js + Socket.IO** (already in the repo)
  - **Server authoritative:** the server decides positions, pickups and the winner
  - Tick rate: **20 per second**
  - Hosting: **one long-running Node server** (not Vercel or other serverless)
  - Device: **laptop browser + keyboard only**, landscape 16:9

#### ④ What to do with the old code (repo risk)
- **Problem:** `src/`, `server/` and `README.md` belong to **a different game** (The Great Secret Unlock). The AI will get confused.
- **Simple default:** Move the old code to `archive/` (or keep it on a git branch and remove it from main). The Express + Socket.IO setup can be reused.
- Move `design/01-*.png … 14-*.png` and the old wireframes to `design/archive/`. Only `finalGameFlowchart/` is the source of truth.
- Do not give `GAME_DEVELOPMENT_LEARNING_JOURNEY.md` or `GAME_DEV_IMPROVEMENT_REPORT.md` to the AI.
- `.next/` and `test-results/` should be git-ignored.

#### ⑤ Team size (G7)
- **Simple default:** **Maximum 3 per team.** At least 3 players in total to start (existing rule). Uneven teams (3 vs 2) are allowed.
- **Formula (all stages):** `N` = active players. Map pieces = N, hands = N, unlock time = 5 s for 3 players, 7 s for 2. If a team drops below 2, it loses (after 60 s).

#### ⑥ Progress bar (G10)
- **Simple default:** Progress moves one step **only when a stage is completed**. Distance inside a stage is not counted.

#### ⑦ Match timer / stalemate (G9, C11)
- **Simple default:** **30-minute** limit for the whole match. At the limit, the team that finished more stages wins. A tie is a draw.
- To avoid a Stage 4 stalemate when someone forgets the map: **press `M` to view your own map piece again (30 s cooldown).**

#### ⑧ Level layouts (G5)
- **Simple default:** **The AI designs a simple layout for all 7 stages.** One JSON file per stage (`levels/stage1.json` … `stage7.json`). We can change them later.

#### ⑨ Numbers (G6): one `constants.json`
No number should be written inside code. Starter guesses:

| Item | Starter value |
|---|---|
| Walk speed | 200 px/s |
| Web: duration / range / cooldown | 3 s / 300 px (shot straight, one target) / 5 s |
| Shield duration | 5 s. Blocks both Web and Sticky Trap |
| Sticky Trap | Placed on the ground. Lasts 30 s. Radius 40 px. 50% slow for 3 s. Affects your own team too. |
| Power-up expiry | 2 minutes (already defined) |
| Per power-up type | Hold 1 only. If you already have one, you cannot pick up another. |
| Pickup respawn | None. One-time only. |
| Reconnect | 60 s (already defined) |
| Map fade | 5 s (already defined) |
| Treasure unlock | 5 s with 3 players, 7 s with 2 (already defined) |
| Match limit | 30 minutes |

#### ⑩ Settings, Host, Labels (C9, C10, C13, G12)
- **C9 Settings:** Available in every stage. **It does not pause the game.** Controls are per player only.
- **C13 Host:** **The next player in join order** becomes host. (I believe this is the intent. Please confirm.)
- **C10 / G12 Labels:** Every label gets a one-line definition (table below).

| Label | Meaning |
|---|---|
| OPEN | This gate/bridge/lane can be crossed now |
| FREE / PRESSED | Nobody is on the plate / someone is standing on it |
| BLOCKED | Cannot be crossed right now |
| SLOWED | You are slowed by a Sticky Trap |
| SHIELDED | Your Shield is active |
| CRACKING! / SUNK | The stone is cracking / has sunk |
| ROTTEN | A rotten boat part. Unusable. |
| SEARCH | You can search this spot for a part |
| RIVALS CLOSE | The rival team is near the treasure (warning only) |

### 4.2 Phase 1 rules, stage by stage (simple form)

> These are the "basic version" rules. Each has one idea: **when this is done, the next stage opens.** When a stage is finished, the whole team moves to the next stage together (G13). One player cannot run ahead alone.

| Stage | Simple Phase 1 rule |
|---|---|
| **1** | Players share one field. Power-ups are picked up automatically. The stage ends when the whole team reaches the exit. Web and Sticky Trap can be used on rivals. |
| **2** | To open the gate, the required teammates (N) must hold `E`. Once it opens, the stage ends when the whole team has crossed. |
| **3** | Each team has its own lane (a rival cannot enter it). **While one player holds `E` at the lever**, the bridge is visible. If they let go, the bridge vanishes and anyone on it falls. Plate: someone must stand on it for the bridge to open (with 3 players; with 2 players only the lever applies). Power-ups do not affect the lever holder. **A fallen player respawns at the start of the bridge after 3 s.** Rope rescue is Phase 2. |
| **4** | With N players, the map is split into N pieces and each player gets one. The server sends a piece **only to its owner**. It shows for 5 s, then fades. `M` shows it again (30 s cooldown). **Team text chat** (`Enter`), team only, up to 100 characters. Putting all pieces together reveals the route for the Stage 5 maze, which must then be walked in Stage 5. Stage 4 ends when everyone reaches the Stage 4 exit. |
| **5** | **One maze with 2 entrances**, separate at the start and merging in the middle (C3). **No switch** (C1). **No lava** (C2). Doors open automatically on touch. A dead end is just a blocked end. One Shield pickup in the maze. **Vision: a small circle around each player, shared across the team** (C4). A rival is visible only if inside your team's combined vision. The server does not send other players' positions at all. |
| **6** | One shared field. You cannot walk on water (if you fall in, you respawn at the last stone or the start after 3 s). Walking onto stones is enough, with no jump. **If someone stands on a stone for 4 s it becomes CRACKING!, 2 s later it is SUNK, and 10 s later it returns.** Any number of players can stand on one stone. Reaching the exit ends the stage. |
| **7** | **C5 resolution: "find 4 parts, fit them in order" (the form shown on screen 07).** Each team has its own boat, starting from 0. A player can carry one part at a time. A ROTTEN part is unusable and is dropped automatically. Once all 4 parts are fitted, the boat sails to the treasure on its own (no steering). Near the treasure, all N players hold `E` (5 s / 7 s) to unlock. If anyone lets go, progress resets to 0. **C12: rivals cannot interrupt (except with power-ups). The first team to finish unlocking wins. If two finish in the same tick, the server's first received message wins.** |

#### Basic power-up rules (G23 simplification)
- Shield and Web at the same moment: if Shield is active, Web does not hit.
- Sticky Trap cannot be placed on a bridge or a stone.
- A frozen or disconnected player cannot use power-ups.
- Power-ups work during the Stage 4 map fade.
- A Web already applied is not cancelled when someone grabs the lever. Only a Shield active *before* the hit protects.

#### Interaction matrix (G14): who shares what

| Stage | Can see rivals? | Powers on rivals? | Shared |
|---|---|---|---|
| 1, 2 | Yes | Yes | The whole field |
| 3 | Not outside own lane | No (lanes are separate) | Nothing |
| 4 | Separate maps | No | Nothing |
| 5 | Only within vision | Yes | The middle of the maze |
| 6 | Yes | Yes | The stones |
| 7 | Yes | Yes | The water and the treasure |

### 4.3 Remaining gaps, simple Phase 1 rule

| ID | Topic | Simple Phase 1 rule |
|---|---|---|
| G11 | Missing screens | Join/name entry, TEAM IS FULL, NAME EXISTS, a simple "RECONNECTING 0:60" overlay, and the same Victory screen for the loser. Others later. |
| G15 | Stage 4/5 map data | **Two fixed maps** (one per team, different from each other). The Stage 5 maze contains the same routes. Random maps later. |
| G16 | Stage 5 maze | The hex shape is **for the look only**. Walking is normal free movement with wall colliders. |
| G17 | Stage 6 stones | As in 4.2, scripted |
| G18 | Stage 7 | As in 4.2 |
| G19 | Coins/Diamonds | 1,250 coins + 12 diamonds as fixed text. Not saved. |
| G20 | Play Again | Phase 1 has "Back to Lobby" only. The invite link stays alive. |
| G21 | Reconnect identity | A token in browser localStorage. Return within 60 s and you get the same slot. Not possible from another device. No new joins after the match starts. If you leave on purpose there is no 60 s wait; the slot is freed immediately. |
| G22 | Rule 7 (both teams below 2) | The team whose timer expired first loses. |
| G24 | Audio | Phase 1 is silent. |
| G25 | Accessibility | Show the words "BLUE/RED" along with the colour. Names: 3–12 characters, English letters/digits only. |

### 4.4 How do we know Phase 1 is done? (Acceptance criteria)

**Lobby**
1. A player can create a game and share an invite link. Others can join by entering a name.
2. A duplicate name shows "PLAYER NAME ALREADY EXISTS". A full team shows "TEAM IS FULL".
3. Start works only with at least 3 players.
4. If the host leaves, the next player in join order becomes host.

**Core**
5. All players see others moving in real time in their own browsers.
6. A player cannot walk through walls.
7. A Web hit freezes the rival for 3 s. A Shield blocks it.

**Stages**
8. Stage 2: the gate opens only when the required N teammates hold `E`.
9. Stage 3: a Red player cannot enter the Blue lane. Releasing the lever makes the bridge vanish, and a fallen player respawns after 3 s.
10. Stage 4: each player has a different map piece. Other pieces are never sent to the client (not even visible in the browser network tab).
11. Stage 5: if a rival is outside your vision, their position is not sent to your client.
12. Stage 6: standing on a stone for 4 s makes it CRACKING!, then SUNK, then it returns.
13. Stage 7: the boat moves only after all 4 parts are fitted. A ROTTEN part does not fit.
14. With 2 active players, the treasure unlocks in 7 s with HANDS 2/2. With 3 players, in 5 s.

**End and reconnect**
15. The first team to open the treasure gets the Victory screen. Back to Lobby works.
16. A player who returns at 59 s resumes the same slot.
17. If a match passes 30 minutes, it ends by the limit rule.

---

## Section 5: Phases 2, 3 and 4 (player experience and engagement improvements)

After Phase 1 works, take these in order.

### Phase 2: Game feel / polish (make it good to play)
- [ ] **Final art:** sprites and animations (replace the placeholders)
- [ ] **Audio:** sound effects, background music, mute (G24)
- [ ] **Visual feedback:** hit effects, particles, screen shake, power-up glow
- [ ] **Mobile / touch controls**, on-screen buttons, swipe to switch team (G4, G11)
- [ ] **Real Jump / Climb / Swim** movement (so Stage 6 feels right)
- [ ] **Rope rescue** with full rules (G8)
- [ ] **In-stage distance in the progress bar** (G10)
- [ ] **Tutorial / first-time hints:** 3 lines of explanation at the start of each stage
- [ ] **Colour-blind mode** and localisation (G25)
- [ ] **Settings:** volume, control remapping (C9)

### Phase 3: Fairness and robustness
- [ ] **Lag handling:** interpolation, prediction (G4)
- [ ] **Anti-cheat hardening:** server validation, rate limits
- [ ] **4+ players per team** (G7) with new formulas
- [ ] **Full reconnect UX:** late return, crew scale-up, connection-lost screen (G11, G21)
- [ ] **Reconnect from another device** (G21)
- [ ] **All power-up interaction edge cases** (G23)
- [ ] **Stalemate hint system:** a hint when a team is stuck too long (G9)
- [ ] **Load testing:** many matches at once, hosting scale
- [ ] **Automated end-to-end tests** for every stage
- [ ] **Balance tuning:** adjust numbers after playtests (G6)

### Phase 4: Engagement (make players return)
- [ ] **Play Again / rematch vote** (G20), keeping the same teams
- [ ] **Player profile, persistent coins and diamonds** (G19)
- [ ] **Leaderboard, stats, achievements**
- [ ] **Random maps** every match (G15)
- [ ] **New stages / new power-ups**
- [ ] **Voice chat or quick-phrase buttons** (G3)
- [ ] **Spectator mode, replays**
- [ ] **Practice / solo mode**
- [ ] **Emotes, cosmetics, skins**
- [ ] **Daily challenges, ranked matches**

---

## Section 6: How to build Phase 1 (milestones)

Because Phase 1 has 7 stages, **do not build it in one prompt.** Split it into 5 milestones. After each one, play it and pass its tests before starting the next.

| Milestone | What to build | Tests (from 4.4) |
|---|---|---|
| **M1** | Server + Lobby: create, link, join, teams, names, host, Start | 1–4 |
| **M2** | Real-time core: movement, HUD, power-ups, **Stages 1 and 2**, reconnect | 5–8, 16 |
| **M3** | **Stages 3 and 4**: bridge, lever, plate, map pieces, chat | 9, 10 |
| **M4** | **Stages 5 and 6**: maze + vision, floating stones | 11, 12 |
| **M5** | **Stage 7**, treasure, Victory, Back to Lobby, match timer | 13–15, 17 |

### Spec files to write before starting
1. `doc/GAME_SPEC.md`: stage rules from Section 4.2 plus the label dictionary
2. `doc/constants.json`: the numbers from Section 4.1 ⑨
3. `doc/TECH_SPEC.md`: stack, tick rate, events, state machine (Lobby → Stage 1…7 → Victory), reconnect token

---

## Section 7: Checklist before starting Phase 1

(Tick each one if my default is fine. Tell me if you want something different.)

**General**
- [ ] Everything is **top-down**, 4 directions, no separate jump/climb
- [ ] Interact key = `E`, items are auto-picked up
- [ ] Phaser + Node + Socket.IO, server authoritative, 20 ticks/s
- [ ] Hosting = one long-running Node server. Desktop browser only
- [ ] Old code and old design files go to `archive/`
- [ ] Team max = 3, minimum total = 3 to start, N-formulas (4.1 ⑤)
- [ ] Progress = only when a stage is completed
- [ ] Match limit = 30 minutes. `M` re-view in Stage 4
- [ ] The AI designs layouts, in `levels/*.json`
- [ ] All numbers live in `constants.json`
- [ ] Settings do not pause. Host = next in join order
- [ ] Placeholder art, no audio

**Stage decisions**
- [ ] Stage 3: lever + plate + separate lanes, 3 s respawn on fall, rope in Phase 2
- [ ] Stage 4: simple team text chat, `M` re-view, 2 fixed maps
- [ ] Stage 5: one maze, 2 entrances, no switch, no lava, team-shared vision
- [ ] Stage 6: scripted stones (4 s → crack, 2 s → sink, 10 s → return)
- [ ] Stage 7: "find 4 parts, fit in order", a separate boat per team, tie = first message
- [ ] We accept the 17 acceptance criteria in 4.4

Shall I draft `GAME_SPEC.md`, `constants.json` and `TECH_SPEC.md` next?
