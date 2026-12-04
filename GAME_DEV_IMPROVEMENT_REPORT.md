# Game Development Improvement Report

**Period analysed:** 24 November – 3 December 2026
**Source:** Pi chat history (`~/.pi/agent/sessions`)
**Projects covered:** *The Great Secret Unlock* (`secretGame`, main focus) and the `gd-math-config` level-data repo (small side thread)

## Table of contents

- [Bottom line](#bottom-line)
- [Day-by-day timeline](#day-by-day-timeline)
- [What you learnt that is new](#what-you-learnt-that-is-new)
  - [1. Game design](#1-game-design)
  - [2. How a multiplayer game actually works (technical)](#2-how-a-multiplayer-game-actually-works-technical)
  - [3. Working with a reviewer and with AI](#3-working-with-a-reviewer-and-with-ai)
- [How your improvement shows up](#how-your-improvement-shows-up)

## Bottom line

- **You have improved clearly as a game designer and as someone who specifies a game.** On 24 Nov you pasted a 30,000-character "build me everything" prompt. By 3 Dec you were giving short, exact instructions, such as "lever at the bridge start, pressure plate at the bridge end, bridge stays up while the lever is held".
- **The game concept changed a lot.** It went from a 5-player text-puzzle mystery to a 2-team competitive 2D island race with power-ups. That shows you can iterate, but it also means nothing is frozen yet.
- **Next milestone:** one small playable 2D stage. You have good design material now, but you have not built from it yet.

## Day-by-day timeline

| Date | What you did | What was new that day |
|---|---|---|
| **24 Nov** | Pasted a master prompt for a 5-player puzzle game and ran it. Hit a build error and asked how to set up `.env.local` and Supabase keys. Then pasted a second master prompt to remove Supabase and run locally. Asked for solo play, smaller teams and easier puzzles. In the `gd-math-config` repo you edited level statuses, hit a commit-hook failure, and asked how to test for missing tagged levels. | Backend vs hosted service, environment variables, API keys, why a game needs a server for real time, and testing data. |
| **26 Nov** | Asked for a bigger PIN display and a PIN copy button. Limited the game types to two. Split it into single-player and multiplayer. Noticed the "5 riddles for 1 person" logic problem. Passed on your senior's feedback ("looks like an application, not a game") and asked for game-style screens with NPCs and jumbled-letter answers. Directed a long run of separate screen images, one at a time. | Game feel vs app feel. Solo and team modes need different rules. Visual direction (navy and gold theme). One screen per file and clear naming. |
| **27 Nov** | Asked the AI to rank your ideas on engagement and replay value. Specified split clues: each player gets part of a clue and the team must combine them. Required N players to get N riddles. Reported real bugs (admin sign-in, two players seeing the same riddle, the answer shown above the riddle, PIN paste). Moved from final visuals to black-and-white wireframes. Proposed four visual puzzle types. | Asymmetric information as a collaboration mechanic. Game logic before visuals. How browser cookies affect multiplayer testing. How a puzzle title can leak the answer. Wireframes vs mockups. |
| **28 Nov** | Edited wireframes in detail: removed reset buttons, replaced the pattern puzzle with "Number Climb", and set which number is visible. | Defining a puzzle precisely (what is hidden, what is shown, what the player does). |
| **30 Nov** | Moved from the puzzle game to a "civilization survival" concept. Built a sunburst-style flowchart with stages, lives, a team-wide fail rule, and a 3-phase roadmap (phase 2: parallel teams, phase 3: stealing between teams). Rewrote the stage details and asked how to make the stage text readable. | Stage-based game flow. Lives, risk and sharing. Roadmapping a game in phases. Information density. |
| **1 Dec** | Organised the wireframes into folders. Asked for a Phase 1 time estimate, with and without AI. Brought in a "treasure hunt for 3–6 players" design document. Asked how to improve collaboration. | Production thinking. The estimate gap between a full MVP (about 14–20 weeks for an experienced developer) and an AI-assisted proof of concept (about 3–4 weeks). |
| **2 Dec** | Had the document ranked on collaboration, engagement, fun and game loop. Found the game was "linear". Asked for loop and engagement ideas. Designed two teams racing on one island with a shared maze. Explored an impostor role (twice rejected as too weak). Added your senior's changes: a night deadline and a disappearing map. | Linear flow vs a repeating loop. Competition adds tension. Shared spaces create player interaction. Role design (impostor with a real impact). Tuning difficulty and fairness (for example a 70% win target). |
| **3 Dec** | Gave the final concept: 2 teams, web, shield and sticky-trap power-ups, vanishing bridge, cave maze, floating stones, team treasure opening. Then reviewed about 11 screens one at a time, covering control icons, bridge logic, per-player map pieces, a harder maze with limited vision, and sinking stones. | Turning a concept into screens and controls. Level mechanics that depend on each other (lever, plate and bridge). Limited vision as a difficulty tool. Giving each player different information. |

## What you learnt that is new

These are inferred from your questions, decisions and corrections. They are not a test of independent skill.

### 1. Game design

- **Game feel is separate from function.** After your senior's review you changed course from "make it work" to "make it feel like a game". That meant NPCs, a theme, drag-and-drop and jumbled letters instead of typed text.
- **Design behaviour before visuals.** On 27 Nov you said, "first fix the gameplay requirements, then we can fix the visual." Your later work followed that order.
- **Collaboration by design.** Instead of a "team score", you built mechanics that force people to talk:
  - split clues that need combining,
  - a helper or rescue system,
  - a bridge lever one person must hold,
  - a map split between players,
  - hands together to open the treasure.
- **Game loop.** You learnt the difference between a linear sequence and a repeating loop, and you saw that your own design was linear.
- **Engagement drivers.** Tension, variety, a payoff moment and a reason to come back. You applied them with a rival team, power-ups, limited vision and a shared maze.
- **Rules need exact conditions.** For example: how a lever works, what happens when someone falls, who can use which power-up, and which stones sink.
- **Difficulty and fairness.** Easier puzzles (24 Nov), a win-rate target, and a harder maze made through structure instead of extra elements.
- **Scope control.** You asked for "easy to implement" 2D visuals, a medium development time, and a phased roadmap.

### 2. How a multiplayer game actually works (technical)

You were mostly directing the AI here. The concrete things you met were:

- **Setup basics:** `.env.local`, the public vs secret keys, and why secrets stay out of Git.
- **Why Supabase was replaced:** you hit a blocker (no credentials) and moved to a local Node + Express + Socket.IO backend with in-memory state.
- **Real-time play:** a PIN, rooms, teams, a host who starts the session, and reconnection.
- **Real bugs and their root causes, from your own testing:**
  - Two players in one browser both got player 2's riddle. The cause was that the player identity is stored in a browser cookie shared across tabs. The fix is separate browsers or devices.
  - The riddle title leaked the answer ("Echo"), so titles are no longer sent to player screens.
  - Admin sign-in broke after a production build ran next to the dev server and left stale build output.
  - PIN copy and paste failed in some cases, so a fallback and a Paste button were added.
- **Quality checks:** the AI ran unit tests (Vitest), browser tests (Playwright), lint and a build before each commit. You asked for commits at sensible points.

**Not shown by the chats:** writing code, debugging by reading code, choosing an engine, or building any of the new island game.

### 3. Working with a reviewer and with AI

- **Using senior feedback.** You turned each review into a concrete change within the same day. The sequence was: "looks like an app" → game-style screens → "functional behaviour as boxes" → black-and-white wireframes → flowcharts.
- **Precise change requests.** Later prompts name the file, the exact change, and often "don't modify the rest".
- **Choosing a cost-aware route.** You asked for one image format, low resolution and a specific cheap model.
- **Sanity-checking the AI.** You asked "is my game engaging?", asked for ranked scores, said "I told you to rank in numbers", and asked for honest opinions before changes ("don't change anything, just tell me").
- **Pushing back.** For example: "I'm telling to modify the image, not any code", and "I asked for more complexity in the maze structure, not extra elements".

## How your improvement shows up

Rough maturity level, by my judgment from the chats:

| Skill | 24 Nov | 3 Dec |
|---|---|---|
| Writing a game idea as clear rules | Beginner | Competent |
| Game loop and engagement thinking | Beginner | Developing |
| Using reviewer feedback | Developing | Strong |
| Scope and feasibility sense | Beginner | Developing |
| Testing and reporting bugs | Developing | Developing (little new bug-testing, since the work was design) |
| Programming independence | Not shown | Not shown |
