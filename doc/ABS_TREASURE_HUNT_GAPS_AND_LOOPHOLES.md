# ABS Treasure Hunt: Gaps and Loopholes (Beginner-Friendly Guide)

You do not need game development knowledge to read this. Every problem is explained as: **what is wrong**, **a simple example**, and **an easy fix**.

**Based on:** your meeting recording (full transcript: `generated/abs-treasure-hunt-meeting-transcript-v2.md`).
**Note:** the older understanding document missed the last 2 minutes of the meeting, which is where your senior asked the questions. This document covers them.

---

## Part 1. Words you will see (read this first)

| Word | Simple meaning |
|---|---|
| **Server** | The one computer that runs the "real" game and decides what is true. Think of it as the **referee**. |
| **Client** | Each player's browser or app. Think of it as a **player**. Players can be dishonest; the referee must not blindly believe them. |
| **Server-authoritative** | The referee (server) decides everything. The player only says "I pressed jump". The server decides if the jump worked. |
| **Room code** | A short random code (like `K7Q2XM`) that identifies one match. It is the end part of the invite link. |
| **Token** | A secret ticket the server gives a player when they join. The player shows this ticket every time. It proves "this is the same person". |
| **Lobby** | The waiting room before the game starts. |
| **Stage** | One screen or level of your game (forest, bridge, maze and so on). Your game has 7 stages. |
| **Power-up** | A collectable item: Web, Sticky Trap, Shield. |
| **Disconnect / reconnect** | A player's internet drops, then comes back. |
| **AFK** | "Away from keyboard". A player who stops playing but stays in the game. |
| **Race condition** | Two things happen at almost the same moment and the game cannot decide who was first. |
| **WebSocket** | A live connection between server and browser, so the server can push updates instantly (who joined, who moved). |

---

## Part 2. Your game in 30 seconds

1. A host creates a match and shares an **invite link**.
2. Players join, enter a username, and wait in the **lobby**.
3. The host starts the game. **Blue team** and **Red team** race through 7 stages:
   forest power-ups, bridge, map clues, maze, floating stones, boat repair, treasure.
4. The first team to open the treasure **wins**.

---

## Part 3. Your senior's 5 questions, with simple answers

### Question 1. "How is the invite link generated?"

**Why it matters:** a link is basically the key to the match. If it is easy to guess, strangers can enter.

**Simple answer you can give:**
1. The host presses **Create Match**.
2. The **server** creates a **random room code** (6 to 8 letters and digits, for example `K7Q2XM`).
3. The link is `https://yourgame.com/join/K7Q2XM`.
4. The server saves this code with: the host, the status (waiting / started), and an expiry time (for example 30 minutes).
5. When a player opens the link and types a username, the server checks the code and gives that player a **token** (a secret ticket).
6. When the match starts (or is full), the link stops working.

**One problem in the current wireframe:** the code `th.game/7K2Q` has only 4 characters. A script could try all combinations in minutes and join other people's matches. Use **at least 6 characters, randomly generated**.

---

### Question 2. "Where do players wait?"

**Why it matters:** you said "wait in the lobby", but the lobby screen was missing. (This is now added as screens 00a and 00b in the wireframes.)

**What the lobby still needs to define:**
- It shows a **live list** of players and which team they are in (Blue / Red).
- What if the **host leaves**? Choose one: another player becomes host, or the match is cancelled.
- What if two players type the **same username**? Choose one: reject, or add a number (`Ravi`, `Ravi2`).
- The **Start button** works only when both teams have enough players (the wireframe says at least 3 each).

---

### Question 3. "On the bridge, only one player has work. The others just run across and wait."

**What is wrong:** the lever holder holds the lever for 60 seconds. The others jump across and then stand around. In a team game this is boring and unfair, because one person does all the work.

**Example:** a team of 4. One holds the lever, one stands on the pressure plate, and two just walk. Those two are "passengers".

**Easy fixes (choose one):**
1. **One lever per player.** The bridge stays up only when *all* levers are held at the same moment. Everyone has a job. (This may be what you meant by "four levers" in the recording.)
2. **Carry task (your senior's idea).** Each player rolls a stone to a plate. The bridge is complete only when *every* stone is placed. Everyone works.
3. **Rotate the job.** Whoever holds the lever must be the last to cross. The role costs time, so the team must plan who does it.

**My recommendation:** option 1. It needs no new art, and everyone is needed.

---

### Question 4. "When Blue finishes the bridge, what stops Red from jumping ahead?"

**What is wrong:** nothing is defined. If the game moves *everyone* to the next screen when *one* team finishes, the slower team loses stages they never played.

**Simple rule:** every team has its **own stage number**, stored on the **server**.

```
Blue team: stage 3 (bridge)  ->  finished  ->  stage 4 (map clues)
Red team:  stage 3 (bridge)  ->  still playing, stays in stage 3
```

- Blue finishing does **not** move Red.
- Red moves to stage 4 only when **all required Red members** finish stage 3.
- The server rejects any request from a team that belongs to a stage it has not reached. This also stops cheating.

---

### Question 5. "In the maze, players just follow one teammate. Where is the other players' role?"

**What is wrong:** one person who knows the route can walk, and everyone else follows like a train. Only one person thinks.

**Easy fixes (choose one or two):**
1. **Split vision.** Each player sees only *some* doors (for example only the **blue** doors or only the **star** doors). The team must talk: "Take my door, now yours."
2. **Two-person doors.** Some doors open only when **two players** press two switches *at the same time*.
3. **Roles.** One player sees the map (Navigator), one can open doors (Opener), one sees farther (Scout).

**My recommendation:** options 1 and 2. They are small changes and force teamwork.

---

## Part 4. Other problems I found (grouped, in order of importance)

Priority labels: **High** = can break the game or make it unfair. **Medium** = weakens the experience. **Low** = polish.

### A. Rules that are unclear or unfair

| # | Problem | Simple example | Easy fix | Priority |
|---|---|---|---|---|
| 1 | **What if the opponent reaches the treasure while we are unlocking it?** You started to explain this (00:10:12) and stopped. | Blue has 2 of 3 hands on the treasure. Red arrives. Who wins? | Decide one rule. Simplest: **the team that gets all hands on first wins**; the server records the time. | High |
| 2 | **Two teams finish at the same moment** (race condition). | Both teams open the treasure within 0.1 seconds. Both screens say "Victory". | The **server's clock** decides. It accepts the first request only, then locks the match. | High |
| 3 | **Web lasts 60 seconds.** A webbed player cannot move at all. | Red webs Blue's lever holder. The whole Blue team is stuck for a minute, and can be webbed again and again. | Make it **5 to 10 seconds**, give **5 seconds of protection** after a hit, and let the player break free by pressing a key quickly. (The wireframe said 3s, which may be closer to correct.) | High |
| 4 | **Shield lasts 60 seconds** and the lever area also gives a shield. | A player becomes untouchable for a long time. | Shield blocks **one hit** or lasts 10 to 15 seconds. Do not stack shields. | Medium |
| 5 | **Teams of different sizes.** | 2 players (Blue) against 4 players (Red). | Require **equal team sizes**, or the match cannot start. | High |
| 6 | **The team ahead stays ahead.** | A team that wins the bridge also gets the clues first, and webs the slower team. The slower team never recovers. | A small **catch-up bonus** for the team behind (for example a stronger power-up spawn). | Medium |
| 7 | **Power-up limits unclear.** Can a player carry 10 Webs? Do items come back after being taken? | One player collects every Web. | Limit each player (for example 2 power-ups), and decide how items respawn. | Medium |
| 8 | **Boat stage depends on a lucky search.** One player finds hidden items and the rest only watch. After that the boat sails by itself. | Team A has an unlucky searcher and loses the whole game here. | Give each player a different part to fix, or add a small task during sailing. | Medium |
| 9 | **Floating stones are always the same.** | Players memorise which stones crack. | **Randomise** weak stones for each match. | Medium |
| 10 | **Fallen player has no timeout.** | A player falls, swims, and nobody helps. They are stuck. | After about 20 seconds, auto-return the player to the start of the stones with a small time cost. | Low |

### B. Map clue stage (stage 4)

| # | Problem | Simple example | Easy fix | Priority |
|---|---|---|---|---|
| 11 | **Piece fades after 5 seconds.** If a player blinks or lags, the clue is lost forever. | Player 2 had a call and missed their piece. The team cannot finish. | Allow **1 or 2 re-views** with a cooldown. | High |
| 12 | **No chat or voice defined.** | Players cannot share clues unless they use another app. | Add **team-only text chat**, or say clearly that outside voice chat is allowed. | Medium |

### C. Technical and cheating problems

| # | Problem | Simple example | Easy fix | Priority |
|---|---|---|---|---|
| 13 | **Players can cheat if the client is trusted.** | A player opens browser tools, sees the whole maze and all map pieces. Or they send "I reached the exit" without moving. | The **server decides everything**. It sends each player **only what they should see** (their own map piece, not the whole map). | High |
| 14 | **Username only, no login.** | Someone joins with another person's name and takes their place. | Use the **token** from Question 1. The username is just a display name. | Medium |
| 15 | **Disconnect (internet drops).** | The lever holder's internet drops. The bridge falls and the team is stuck. | Give a **30 to 60 second grace period**. The player reconnects with their token and continues. After that, release the lever or replace the player. | High |
| 16 | **AFK player blocks the team.** | "All hands on treasure" needs 3 players, but one is asleep. | An **idle timeout** (for example 60 seconds), then the team can vote or the player is removed and the rule adapts (for example "all active players"). | High |
| 17 | **Match never ends.** | A stuck team keeps the match open forever. | A **global timer** (for example 25 minutes) with a defined result. | Medium |
| 18 | **Real-time method is not decided.** | Players see different things because updates are slow. | Use **WebSocket** with the server sending updates every fraction of a second. Decide how much lag is acceptable. | Medium |
| 19 | **Latecomers with the link.** | A stranger opens the link in the middle of a match. | The link stops working once the match starts. | Medium |

### D. Experience and polish

| # | Problem | Easy fix | Priority |
|---|---|---|---|
| 20 | Match length is unknown (7 stages could take 30+ minutes). | Playtest and aim for **15 to 20 minutes**. | Low |
| 21 | No tutorial. Players meet 7 new mechanics. | A short hint at the start of each stage. | Low |
| 22 | Colour-only teams and a 5-second memory puzzle are hard for some players. | Use shapes plus colours, and allow longer fade time as an option. | Low |
| 23 | Coins have no meaning after the match. | Decide: just a score, or saved for a leaderboard. | Low |

---

## Part 5. What to say to your senior (ready answers)

1. **Link:** "The server generates a random room code, expiry and a token for each player. The link stops working after the match starts."
2. **Waiting:** "There is a Player Lobby screen showing a live list of players, teams and host controls."
3. **Bridge:** "We will give every player their own lever task, so the bridge needs all of them."
4. **Skipping ahead:** "Each team has its own stage on the server. A team moves forward only when its own members finish."
5. **Maze:** "We will split the vision and add two-person doors, so players must communicate."

---

## Part 6. Decisions only you can make

Answer these and the design is much clearer:

1. How long should **Web**, **Shield** and **Sticky Trap** last?
2. If the opponent arrives at the treasure first, who wins?
3. What are the **minimum and maximum team sizes**? Must both teams be equal?
4. What did you mean by "four lever press" at 00:03:49?
5. Should clue sharing use **in-game chat** or outside voice?
6. What should happen when a player **disconnects** or goes **AFK**?

---

## Part 7. Suggested order to fix things

1. **First (fixes that break the game):** rules 1, 2, 3, 5, then the server-authoritative design (13), disconnect (15) and AFK (16).
2. **Second (senior's questions):** invite link (Q1), lobby (Q2), per-team stages (Q4).
3. **Third (make it fun):** bridge (Q3), maze (Q5), boat (8), stones (9).
4. **Last (polish):** tutorial, accessibility, match length.
