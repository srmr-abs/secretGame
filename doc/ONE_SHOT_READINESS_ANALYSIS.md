# ABS Treasure Hunt: One-Shot AI Development Readiness Analysis

**Date:** 2026-12-08
**Reviewed:**
- `design/wireframes/finalGameFlowchart/*.svg`, 12 screens: Lobby, 1, 1a, 2 to 8, Treasure Opens, Victory.
- `design/wireframes/finalGameFlowchart/finalWireframes/*.svg`, the 2 sunburst overview flows.
- `doc/GAME_EDGE_CASES_AND_LOOPHOLES.md`.
- The repo layout, to see what code already exists.

I rendered every screen and read all of the embedded text. Every finding below comes from those sources.

## Table of contents

- [1. Verdict](#1-verdict)
  - [Readiness scorecard](#readiness-scorecard)
- [2. Contradictions to resolve first](#2-contradictions-to-resolve-first)
- [3. Critical gaps (a one-shot build will fail or guess)](#3-critical-gaps-a-one-shot-build-will-fail-or-guess)
  - [G1. Movement model and camera are undefined](#g1-movement-model-and-camera-are-undefined)
  - [G2. No interact or action key for core mechanics](#g2-no-interact-or-action-key-for-core-mechanics)
  - [G3. Team communication in Stage 4 is the core mechanic, and it is undefined](#g3-team-communication-in-stage-4-is-the-core-mechanic-and-it-is-undefined)
  - [G4. Multiplayer architecture is not specified](#g4-multiplayer-architecture-is-not-specified)
  - [G5. Level geometry and content data do not exist](#g5-level-geometry-and-content-data-do-not-exist)
  - [G6. Numbers and balance values are mostly missing](#g6-numbers-and-balance-values-are-mostly-missing)
  - [G7. Team size above 3 is not handled](#g7-team-size-above-3-is-not-handled)
  - [G8. Stage 3 bridge mechanics are only half-defined](#g8-stage-3-bridge-mechanics-are-only-half-defined)
  - [G9. No match timer, timeout or stalemate rule](#g9-no-match-timer-timeout-or-stalemate-rule)
  - [G10. Progress bar logic is not defined](#g10-progress-bar-logic-is-not-defined)
- [4. Important gaps (will cause rework)](#4-important-gaps-will-cause-rework)
- [5. Repository risks for a one-shot AI](#5-repository-risks-for-a-one-shot-ai)
- [6. What is already good (keep as-is)](#6-what-is-already-good-keep-as-is)
- [7. Recommended path to a successful AI build](#7-recommended-path-to-a-successful-ai-build)
  - [Step 1: Close the blockers](#step-1-close-the-blockers-about-1-to-2-days-of-design-work)
  - [Step 2: Write three missing spec files](#step-2-write-three-missing-spec-files)
  - [Step 3: Fill the missing screens](#step-3-fill-the-missing-screens)
  - [Step 4: Add acceptance criteria](#step-4-add-acceptance-criteria)
  - [Step 5: Build in milestones, not one shot](#step-5-build-in-milestones-not-one-shot)
- [8. Quick decision checklist](#8-quick-decision-checklist)

---

## 1. Verdict

**Not ready for a true one-shot build. Roughly 55–60% of what an AI needs is in place.**

What you have is strong on *what the game looks like* and on *team and disconnect rules*. It is weak on the three things an AI cannot invent safely:

1. **How the game plays moment to moment.** Movement model, physics, numbers and level geometry are missing.
2. **How the real-time multiplayer works.** Netcode, authority, message protocol and tick rate are not defined.
3. **Contradictions in the documents.** The AI would have to guess which version to follow, and in several places the docs disagree with each other.

If you hand this to an AI today and say "build the game", you will get something that looks like the wireframes but with invented mechanics. Stages 3, 5, 6 and 7 would be the most likely to differ from what you imagine.

### Readiness scorecard

| Area | Status | Notes |
|---|---|---|
| Visual direction / screen layouts | 🟢 Good | 12 detailed screens, consistent HUD and team colours |
| High-level flow (7 stages, win condition) | 🟢 Good | The sunburst overview and stage screens agree on the stage order |
| Lobby and team rules | 🟢 Good | Min 3 to start, uneven teams allowed, name rules, host handoff |
| Disconnect and reduced-crew rules | 🟡 Mostly | Rules are good, but they assume exactly 3 players per team and the UI states are not drawn |
| Power-ups (Web, Shield, Sticky Trap) | 🟡 Partial | Ownership, expiry and friendly-fire rules exist. Numbers and targeting are missing |
| Stage-specific mechanics (3 to 7) | 🟠 Weak | Several contradictions and many undefined numbers |
| Player movement and controls | 🔴 Missing / conflicting | The control map does not match the camera view in the screens |
| Level geometry and content data | 🔴 Missing | Only illustrations exist. There are no tile maps, colliders or spawn data |
| Multiplayer technical spec | 🔴 Missing | No netcode, protocol, tick rate, state machine or deployment target |
| Asset pipeline (art, audio) | 🔴 Missing | The SVGs are mockups, not game-ready sprites. No audio |
| Acceptance criteria / test plan | 🔴 Missing | Nothing tells the AI what "done" means |
| Repo hygiene | 🟠 Risky | The existing code and old docs belong to a different game |

---

## 2. Contradictions to resolve first

These are conflicts *between* your documents or screens. An AI will pick one at random.

| # | Topic | Source A | Source B | Needed decision |
|---|---|---|---|---|
| C1 | **Stage 5 switch** | Edge-case doc, Stage 5: "No teammate needs to hold a switch." | Sunburst: "top-down maze · hold switch". Sunburst and the edge-doc reduced-crew table: "With 2: one holds switch while the other moves." | Does a switch exist in Stage 5 at all? If not, what does the 2-player rule become? If yes, where is it, and what does it open? |
| C2 | **Stage 5 hazards** | Sunburst: "Avoid lava and dead ends". | Edge-case doc: "The orange hex is a door, not lava." The screen shows doors and a "DEAD END" tag, with no lava. | Is there lava or not? If not, remove it from the sunburst. |
| C3 | **Stage 5 entrances** | Sunburst: "teams have separate entries". | Edge-case doc: "different starting points, but they can follow each other at least during the initial part". | Is it one maze with two entrances that merge, or two separate mazes? How do the paths cross, and where do rivals meet? |
| C4 | **Stage 5 visibility** | Sunburst: "Rivals show up only inside your vision range." | Screen tag says "BLUE + RED VIEWS". The meaning is unclear: shared team vision, or both teams' vision? | Define vision. Is it per player or per team? Do teammates share it? |
| C5 | **Stage 7 boat repair** | Sunburst: "one boat ready; the other 60% repaired", "collect a repair kit and repair your boat together". | Screen 07: "BOAT PARTS 1/4 · HIDDEN, FIND · CARRY · FIT IN ORDER", with "SEARCH" and "ROTTEN" tags. | These are two different mechanics. Pick one: repair kit, or find 4 hidden parts in order. |
| C6 | **Stage 7 boat state** | Screen 07 shows Blue's boat already "BOAT READY" while Red is still searching. | The sunburst says the screen shows "one boat ready; the other 60% repaired". | Does each team have its own boat? Does the repair start from 0% for both teams? The screen is a snapshot, not a rule. |
| C7 | **Stage 3 vs Stage 2 gates** | Edge-case doc, Critical #1: "Stage 3 has nothing equivalent" and then "applied". | The doc text is a problem statement, but the status says it was fixed. | Cosmetic, but clean up. An AI reading the "problem" text may treat it as still open. |
| C8 | **Controls vs camera** | Screen 01a lists only MOVE LEFT/RIGHT, JUMP and CLIMB. That implies a side-scroller. | Screens 1, 2, 3, 5, 6 and 7 are drawn top-down or 3/4-view, where Up/Down movement is required. Stage 5 is explicitly "top-down". | Is each stage side-scrolling, top-down, or mixed? This is the single biggest ambiguity for the AI. See Gap G1. |
| C9 | **Settings button** | Only the Stage 1 HUD has the gear icon. | Screen 01a is titled "STAGE 1 · SETTINGS". | Is settings available in all stages? Does it pause the game? Is it per-player only? Controls are per player and should not pause a live race. |
| C10 | **Stage 3 "OPEN" labels** | The bridge screen shows "OPEN" on each bridge lane and "FREE" or "PRESSED" on the plates. | "OPEN" is never defined. It could mean the bridge is up, the gate is open, or the lane is open. | Define every on-screen status label (see G12). |
| C11 | **Reconnect "race timers"** | Edge-case doc: "Race timers keep running". | No screen has a race or match clock. The only timers are power-up timers. The lobby tagline says "BEAT THE SUNSET". | Does a global match timer exist? See G9. |
| C12 | **Stage 7 win condition** | Sunburst and doc: "first team whose active crew (at least 2) opens the treasure wins". Marked "Flow assumption". | Treasure screens show "RIVALS CLOSE" while unlocking. | Can rivals interrupt the unlock? Can they unlock the same chest at the same time? Who wins a tie? |
| C13 | **Host leaves** | Doc: "the next player who joins that game becomes the host". | That is odd. It implies the lobby has no host until someone *new* joins. | Almost certainly you meant "the next player in join order becomes host". Confirm. |

---

## 3. Critical gaps (a one-shot build will fail or guess)

### G1. Movement model and camera are undefined

- Controls: left/right, jump, climb. The screens are top-down or 3/4 views.
- Undefined: whether movement is 2-axis, whether there is a jump arc, and where jump and climb apply.
  - **Jump**: only Stage 6 (floating stones) clearly needs it.
  - **Climb**: used for "CLIMB ▲" onto stones, and possibly ladders. It is never defined elsewhere.
- Missing physics numbers: walk speed, jump distance and cooldown, swim speed, collision shapes, and whether players block each other.
- **Needed:** one table per stage with camera type, movement axes, speed values and collision rules.

### G2. No interact or action key for core mechanics

The control map has Web, Shield, Sticky Trap, Rescue, Jump and Climb. It has no input for:

- Holding the lever (Stage 3). Is it hold-to-engage, or toggle?
- Stepping on or holding the plate. This is probably automatic, but it needs a stated rule.
- Picking up map pieces, boat parts, repair kits, power-ups and ropes. Is it auto-pickup or a button?
- Touching the treasure (Stage 7).
- Opening doors (Stage 5).
- Sharing clues (the "SHARE CLUES" tag on Stage 4).

There is no key for these. **Needed:** one interact key, plus a rule for which actions are automatic.

### G3. Team communication in Stage 4 is the core mechanic, and it is undefined

- Stage 4 depends on players "talking": speech bubbles such as "Start: go right" and a "SHARE CLUES" tag.
- Is it:
  - team-only text chat,
  - quick-phrase buttons,
  - voice chat (WebRTC),
  - or "use Discord or the phone"?
- If text chat: where is the chat box, who can see it (team only), and is there a length limit or profanity filter?
- This choice changes scope a lot. Text chat is small. Voice chat is a large feature.
- **Needed:** a decision plus a wireframe of the chat UI.

### G4. Multiplayer architecture is not specified

None of these are defined anywhere:

- **Tech stack for the game client.** The repo has Next.js and React. A real-time 2D game usually needs Phaser, PixiJS or Canvas. Which one?
- **Server authority.** Is the server authoritative for positions, or does it trust clients? Your own rules ("the server awards the first valid pickup request", "reserve the last slot atomically") imply server authority, but it is not stated as a rule for movement.
- **Tick rate and network model.** Messages per second, interpolation, lag handling.
- **Message protocol.** Client-to-server and server-to-client events.
- **Fog of war and anti-cheat.** Stage 5 hides rivals by vision, so the server must not send hidden players' positions. Stage 4's per-player hidden map piece must likewise be sent only to its owner.
- **Capacity.** Concurrent matches, players per match, and expected latency.
- **Hosting.** In-memory state needs one long-running Node process. A serverless platform such as Vercel does not suit a WebSocket game server. Where will it be deployed?
- **Browser and device targets.** The lobby says "SWIPE TO SWITCH TEAM" and the controls offer on-screen buttons, so mobile is implied. Is it supported, and in which orientation? The screens are 16:9 landscape.

### G5. Level geometry and content data do not exist

- The stage screens are *illustrations*. A game needs data:
  - walkable areas and colliders,
  - spawn points per team,
  - pickup and boat-part positions,
  - gate, lever, plate and rope-point positions,
  - bridge segment layout,
  - the maze graph,
  - stone positions in Stage 6.
- The AI can estimate positions from images, but the result will be approximate and will not match your intended balance.
- **Needed:** either level JSON files for each stage, or an explicit instruction "AI designs the layouts; tune them after the build".

### G6. Numbers and balance values are mostly missing

Only these values are defined: 2 min power-up expiry, 3 s Web, 60 s reconnect, 5 s or 7 s unlock, 5 s map fade, min 3 players to start, and the hands counts 3 or 2.

Everything below is undefined and needs a **constants table**:

| System | Missing values |
|---|---|
| Web | Range, targeting (aimed, nearest, projectile?), cooldown, whether it hits several players |
| Sticky Trap | Placed on the ground or thrown, how long it stays, radius, slow percentage, slow duration, who can trigger it (friendly fire is on) |
| Shield | Duration, whether it is consumed when it blocks something |
| Power-up pickups | Respawn timing, whether pickups are single-use, inventory limit per type, behaviour when you pick up a power-up you already hold (refresh the timer? ignore?) |
| Movement | Walk, swim and slowed speeds |
| Bridge | Vanish timing and cycle, how long it stays down, fall penalty, respawn point |
| Stage 4 | Whether a faded piece can be viewed again |
| Cave | Vision radius ("SMALL"), door behaviour |
| Floating stones | Number of stones, crack time, sink time, whether stones respawn, stone capacity |
| Boat | Number of parts, speed, rotten-part rules |
| Treasure | Hold radius, what happens if a hand lets go |
| Progress bar | How progress is measured between stages (see G10) |

### G7. Team size above 3 is not handled

- The lobby allows uneven teams such as Blue 4 vs Red 3, and "PER TEAM" is adjustable. The maximum is never stated.
- Every stage rule is written for exactly 3, and 2 as the fallback:
  - map pieces are 1/3, 2/3, 3/3,
  - HANDS 3/3,
  - "CREW 2/3",
  - the unlock time is 5 s (3 players) or 7 s (2 players).
- Undefined for a team of 4 or more:
  - number of map pieces, and which players get one,
  - hands needed, and the unlock time formula,
  - lever and plate roles with a larger crew,
  - what "CREW" displays, and the reduced-crew behaviour when a 4-player team drops to 3.
- **Needed:** a max team size, and a general formula: pieces = N active, hands = N active, unlock time = f(N).

### G8. Stage 3 bridge mechanics are only half-defined

- How does the bridge vanish? Is there a timer, or does it only collapse when the lever is released?
- What does the "OPEN" tag mean?
- What happens when the plate holder is webbed, disconnects, or is knocked off the plate?
- Who can use a rope, where do ropes spawn, and how does the rescue interaction work?
- Where does a fallen player respawn, and is there a time penalty?
- What if there are only 2 players and one disconnects mid-crossing?
- The "rope rescue" rules say the rescuer does not fall normally, and if they do, "the next available teammate can take over". The sequence and the fail state are not defined.

### G9. No match timer, timeout or stalemate rule

- The lobby says "BEAT THE SUNSET" and Stage 7 has a sunset sky, but no sunset countdown is drawn or defined.
- The edge-case doc says "race timers keep running", but there is no race timer.
- Undefined: what happens when both teams are stuck (for example Stage 4, where a piece fades and nobody remembers the route), or when a match runs for an hour.
- **Needed:** a decision on a match time limit, a per-stage limit, or a hint or reset mechanic. Without it, a match can deadlock.

### G10. Progress bar logic is not defined

- The top bar shows two team markers along 7 stage ticks, so it is a continuous progress value.
- How is progress computed? Per-stage completion only, or distance travelled within the stage? Is it the team average or the leader? What happens during Stage 4 or Stage 7, where nobody "moves forward"?
- This also reveals which team is ahead, which is a gameplay feature (information leakage), but it is not stated as a rule.

---

## 4. Important gaps (will cause rework)

| # | Gap | Detail |
|---|---|---|
| G11 | **Missing screens** | No screen for: join or name entry (the invite link is shown, but not what the joiner sees); the lobby error states (TEAM IS FULL, PLAYER NAME ALREADY EXISTS); the reconnecting overlay ("RECONNECTING 0:60"); late return after 60 s; crew scaling up at a safe moment; the loser's own result screen (the victory screen shows both teams); pause or leave-match; a connection-lost screen; and a full on-screen touch-control layout (01a only lists icons). The edge-case doc itself says reconnect UI states "are not drawn yet". |
| G12 | **Status label dictionary** | Labels such as OPEN, FREE, PRESSED, BLOCKED, ROTTEN, SEARCH, SLOWED, SHIELDED, SWIMMING, CRACKING!, SUNK, RIVALS CLOSE, FREE SHIELD appear on screens without a definition. Each needs a trigger rule and a state. |
| G13 | **Stage transitions** | Is the world seamless or are the stages separate scenes? Can a fast player run ahead into Stage 4 alone? Does the team move to the next stage together, or does the first to arrive trigger it? Stage 4 says "across the bridge each player gets one map piece", but when is that triggered? |
| G14 | **Stage-by-stage interaction matrix** | It is unclear which stages are shared with rivals and which are separate. Stage 1 and 2: shared. Stage 3: separate lanes. Stage 4: separate maps. Stage 5: separate entrances that merge. Stage 6: shared field. Stage 7: shared water and shared treasure. Build one table that says, per stage, who is visible, who can use powers on whom, and what is shared. |
| G15 | **Stage 4 map content** | The map pieces show hex fragments with a path and an X. The data model is missing: the maze graph, how pieces are cut, how the 2-player re-split works, whether the maze is fixed or random per match, and whether the two teams get different mazes (the doc says "both teams will not get the same map"). Stage 5 must also match the Stage 4 clues, or the puzzle fails. |
| G16 | **Stage 5 maze mechanics** | Hex grid size, movement (hex-step or free), how doors open and what "Doors lead up" means, what a "DEAD END" does, and how a "SHIELD" pickup inside the cave works. |
| G17 | **Stage 6 stones** | Which stones crack, and is that random or scripted? Can two players stand on one stone? What does a cracking stone do to a player (fall in, swim)? What happens to a swimming player who cannot reach a stone? Both teams share the field, so one team's cracked stone affects the other. The rule "can't swim straight to exit" needs a boundary definition. |
| G18 | **Stage 7 details** | The four boat parts (plank, oar, sail, wheel) and "fit in order", how many parts each player can carry, what "ROTTEN" does, how the boat is steered (automatic or manual), and whether rivals can sabotage a boat. "More powers wait there" needs positions and the respawn rule. |
| G19 | **Treasure and prize** | "1,250 coins and 12 diamonds" are displayed. Are they fixed constants, or tied to anything? The loser gets nothing shown. There is no persistence, profile or currency. Treat them as constants unless you say otherwise. |
| G20 | **Play Again / Back to Lobby** | Does Play Again keep the same teams and players? What if someone has left? Is there a vote? Does Back to Lobby keep the invite link alive? |
| G21 | **Reconnection identity** | How does a returning player reclaim their slot: a token in browser storage, or the name? What if they come back on another device? What is the policy for someone who joins via the link after the match started (the doc says team switching is locked, but not late joining)? What happens to the 60 s clock if the player intentionally leaves? |
| G22 | **Rule 7 unconfirmed** | "Both teams below 2 at once: the team whose timer expired first loses." The doc itself says this is not confirmed. |
| G23 | **Power-up interactions** | Web on a player who is crossing the bridge, on a swimming player, or on a lever holder (the lever shield blocks power-ups, but the doc does not say whether a web already applied is cancelled). Sticky Trap on a bridge or on a stone. Shield versus Web used at the same moment. Powers used by a frozen, disconnected player. Do powers work during the Stage 4 fade? |
| G24 | **Audio** | No sound effects, music, or mute setting are mentioned anywhere. |
| G25 | **Accessibility and localisation** | Teams are distinguished mostly by blue and red. Labels help, but a colour-blind pass is not defined. Language is English only (assumed). Name length and allowed characters are not defined. |

---

## 5. Repository risks for a one-shot AI

1. **The existing code is a different game.** `src/`, `server/`, `README.md`, `package.json` (name "the-great-secret-unlock"), `scripts/seed-puzzles.ts`, `puzzle-assets/` and `e2e/` all belong to *The Great Secret Unlock*. That game is a riddle and clue game with PIN joining and an admin login. It has no real-time movement. The AI may try to extend it, or get confused by it.
   - **Action:** decide explicitly. Either "delete or archive the old code and start fresh", or "keep the Express and Socket.IO scaffold and replace the game logic". Say so in the prompt.
2. **Old design files are mixed in.** `design/01-*.png` to `14-*.png` and `design/wireframes/0*.png`, `08-sunburst-user-flow.svg` and `modifyWireframes/` are older designs. Your edge-case doc says the older wireframes were not used. Move them to `design/archive/` so the AI treats `finalGameFlowchart/` as the single source of truth.
3. **Other docs describe the old game.** `GAME_DEVELOPMENT_LEARNING_JOURNEY.md` and `GAME_DEV_IMPROVEMENT_REPORT.md` are retrospectives, not specifications. Keep them out of the AI's context.
4. **Stale build output.** `.next/`, `test-results/` and `tsconfig.tsbuildinfo` are build artifacts. They are harmless, but make sure they are git-ignored so they are not read as source.
5. **The SVG wireframes are mockups.** Each is an illustrated screen, not a set of sprite assets. The AI can re-draw characters and tiles in code, or you can supply sprites. Decide which.

---

## 6. What is already good (keep as-is)

- A consistent HUD design: progress bar, stage counter, three power-up slots with timers.
- A clear team model: 2 teams, min 3 to start, uneven allowed.
- Detailed lobby decisions: switching, full teams, name collisions.
- A clean disconnect model: 60 s freeze and invulnerability, then adaptation, with a loss threshold of fewer than 2.
- Per-stage reduced-crew rules (a good table).
- Power-up ownership, per-player expiry, friendly fire and Shield coverage.
- Stage 3 lane ownership and lever shield, which close the main exploits.
- A defined win flow: Treasure Opens, then Victory with 2 OF 3 support.

---

## 7. Recommended path to a successful AI build

A one-shot of the entire game is **too risky**. Do these steps instead, in order.

### Step 1: Close the blockers (about 1 to 2 days of design work)

Answer these, in this order:

1. **C8 / G1:** camera and movement model per stage.
2. **C1, C2, C3, C4:** Stage 5 contradictions.
3. **C5, C6:** Stage 7 boat mechanic.
4. **G3:** how Stage 4 team communication works.
5. **G7:** maximum team size, and the N-player formulas.
6. **G9 / G10:** match timer or stalemate rule, and progress bar formula.
7. **G4:** the technical stack and hosting target.
8. **Section 5, item 1:** what happens to the old code.

### Step 2: Write three missing spec files

Put them in `doc/` so the AI has a single, unambiguous source.

1. **`GAME_SPEC.md`** with the rules per stage in one place, the interaction matrix (G14), the status label dictionary (G12), and the N-player formulas.
2. **`CONSTANTS.md` or `constants.json`** with every number in G6.
3. **`TECH_SPEC.md`** with stack, server authority, tick rate, event list, state machine (Lobby, Stage 1 to 7, Victory), fog-of-war rules, reconnect and token rules, and deployment.

Optionally add a `levels/` folder with JSON for each stage, or tell the AI to design the layouts.

### Step 3: Fill the missing screens

Draw: the join or name-entry screen, the lobby error states, the reconnecting overlay, the late-return and scale-up states, the loser result screen, the pause or leave menu, and the touch layout.

### Step 4: Add acceptance criteria

For each stage, give 3 to 5 testable statements. Examples:

- "A red player cannot enter the blue bridge lane."
- "With 2 active players, the treasure unlocks in 7 s with HANDS 2/2."
- "A player who returns at 59 s resumes the same slot."

### Step 5: Build in milestones, not one shot

Even with perfect specs, one prompt for a 7-stage real-time multiplayer game is unlikely to succeed. A realistic split:

| Milestone | Scope |
|---|---|
| M1 | Server and lobby: create match, invite link, join, teams, switch, names, host, start |
| M2 | Real-time core: movement, HUD, progress bar, power-ups (Stages 1 and 2), reconnect and crew logic |
| M3 | Stages 3 and 4: bridge, lever, plate, rope, map fragments, chat |
| M4 | Stages 5 and 6: maze with fog of war, floating stones |
| M5 | Stage 7, victory flow, Play Again |
| M6 | Polish: audio, touch controls, accessibility, e2e tests |

Each milestone should end with something playable and a passing test run, which gives you a checkpoint before the next one.

---

## 8. Quick decision checklist

Tick these off before starting the build.

- [ ] Camera and movement model is defined per stage (G1, C8)
- [ ] Interact key and auto-actions are defined (G2)
- [ ] Stage 4 communication method is chosen (G3)
- [ ] Tech stack, server authority, tick rate and hosting are chosen (G4)
- [ ] Level layouts are provided, or the AI is told to design them (G5)
- [ ] The constants table is complete (G6)
- [ ] Max team size and N-player formulas are set (G7)
- [ ] Bridge mechanics are fully defined (G8)
- [ ] Match timer or stalemate rule is decided (G9)
- [ ] Progress bar formula is defined (G10)
- [ ] All contradictions C1 to C13 are resolved in the docs
- [ ] Missing screens are drawn (G11)
- [ ] Status label dictionary is written (G12)
- [ ] Stage transitions and the interaction matrix are written (G13, G14)
- [ ] Stage 4 and Stage 5 maze data model is defined (G15, G16)
- [ ] Stage 6 and Stage 7 details are defined (G17, G18)
- [ ] Reconnect identity and late-join rules are decided (G21)
- [ ] Old code and old design files are archived or explicitly scoped
- [ ] Art and audio approach is decided (placeholder, code-drawn, or supplied)
- [ ] Acceptance criteria exist per stage
