# Game Development Learning Journey

**Review period:** 24 November–3 December 2026  
**Project:** *The Great Secret Unlock* and its evolving 2D multiplayer treasure-hunt concept  
**Evidence reviewed:** 36 Pi session logs for this project, containing about 215 user-message entries, plus the repository and its design files. Message counts include follow-up corrections and short commands, not 215 separate lessons.

## Table of contents

- [Executive summary](#executive-summary)
- [Timeline from the Pi chats](#timeline-from-the-pi-chats)
  - [Observed elapsed time](#observed-elapsed-time)
- [What you appear to have learned or practiced](#what-you-appear-to-have-learned-or-practiced)
  - [Game-design fundamentals](#game-design-fundamentals)
  - [Visual and documentation workflow](#visual-and-documentation-workflow)
  - [Technical awareness](#technical-awareness)
- [How your improvement appears](#how-your-improvement-appears)
- [Estimated course time to reach your current knowledge](#estimated-course-time-to-reach-your-current-knowledge)
- [Recommended next steps](#recommended-next-steps)
- [Bottom line](#bottom-line)

## Executive summary

Your chats show two connected but distinct efforts:

1. **An existing browser-game proof of concept (POC):** You began by asking for help with setup, local operation, bugs, and changes to an existing mystery/puzzle game. The POC was already present at the start of the review period; the chats do not show you building its entire codebase from zero.
2. **A new, evolving game-design direction:** You developed the concept from a text-heavy cooperative mystery game into a more visual, primarily 2D, competitive multiplayer island/treasure-hunt arena. By 3 December, you were specifying stage-by-stage gameplay and requesting screen designs that would be practical to implement. This new arena concept is still at the **design and pre-production stage** in the evidence reviewed; its flowcharts and screen SVGs are not proof that the arena is playable in-game.

The strongest improvement is in **game-design thinking and communicating requirements**. Your requests become more specific about player roles, mechanics, collaboration, win/loss conditions, visual style, and implementation scope.

## Timeline from the Pi chats

| Date | What you discussed or worked through | What this shows you practiced |
|---|---|---|
| **24 Nov** | You supplied a detailed implementation brief for a five-player cooperative puzzle game, then discussed migrating an existing Supabase-dependent POC to run locally. You asked beginner questions about environment setup and keys, requested easier puzzles, and identified that solo play and smaller teams should be supported. | Starting from a beginner position with setup and architecture questions; clarifying requirements; recognizing that team size and solo play change puzzle assignment and game flow. The POC itself already existed, so this is not evidence that you independently built it from scratch. |
| **25 Nov** | No project session log was found for this date. | No reliable day-specific conclusion. |
| **26 Nov** | You relayed senior feedback that the POC felt like an application rather than a game: the visuals were generic and NPCs were missing. You requested separate game-like screens and refined solo versus multiplayer flows. You clarified that a three-player team should receive three puzzles and separate clue contributions, then asked for an honest review of whether the designs felt like a mystery game. | Using feedback to improve a concept; distinguishing game feel from ordinary app UI; translating a core rule—one puzzle per player—into screens and flows; checking the experience from a player's perspective. |
| **27 Nov** | After further senior feedback, you shifted from final-looking visuals to simple functional wireframes, and said gameplay requirements should be settled before polishing visuals. You asked whether the mystery felt satisfying, engaging, and replayable. You described clues that must be combined by teammates, requested fixes for admin sign-in, PIN copying, duplicated player puzzles, and answer placement, and explored more visual puzzle types such as zigzag, number memory, locks, and sliding puzzles. | A notable design-process improvement: define behavior before decoration. You also practiced converting feedback and observed bugs into concrete acceptance requirements, and began looking for ways to make play less text-heavy. |
| **28 Nov** | You organized designs into wireframes and refined puzzle rules, including Number Climb: players remember hidden numbers and reveal/select them in ascending order. You made detailed corrections about which number is visible, which controls or labels should appear, and what should be removed. | More precise mechanic design and visual communication; attention to how a player learns a puzzle through the screen. |
| **29 Nov** | No project session log was found for this date. | No reliable day-specific conclusion. |
| **30 Nov** | You asked for an overview diagram, then explored a civilization-survival version with stages for shared-world entry, resource gathering, building, puzzle unlocks, clues, and a final secret. You refined the diagram for readability and added ideas about lives, death, sharing lives, and future implementation phases. | Broadening from individual puzzles to a multi-stage game loop; considering dependencies between mechanics; learning to simplify diagrams after noticing that too much text makes them hard to read. |
| **1 Dec** | You worked on clickable/detail views and clearer ways to present stage information. You asked for a Phase One development-time estimate, including an AI-assisted POC estimate, and then updated the concept toward a cooperative island treasure hunt for three to six players. | Thinking about production scope and feasibility, not just ideas; separating a high-level overview from detailed player gameplay; developing collaboration as a central design goal. |
| **2 Dec** | You examined engagement, collaboration, and the game loop; explored two teams entering the same island and competing to reach a treasure; considered shared obstacles, changing obstacle variants, fairness, timers, and recovery for fallen players. You then explored an impostor role, pushed for a meaningful role, and emphasized a roughly 20-minute, mainly 2D arena game with moderate implementation effort. You refined the premise further, including a darkness deadline, disappearing map information, and how an impostor or saboteur should affect the finale. | Comparing alternative game structures, asking about engagement and fairness, and iterating on core-loop and role design. This day also shows that the concept was still changing; not every idea discussed became part of the final direction. |
| **3 Dec** | You stated the competitive two-team island concept more firmly, with web, shield, and sticky-trap abilities. You requested a web-game presentation and separate, implementable 2D stage screens. You removed the sinking-island/sunset alarm idea in favor of a race where the first team to reach the treasure wins. You refined controls, bridge logic, individual map fragments, a more challenging cave maze, limited visibility, floating stones that may sink, swimming, and a team victory in which all members participate. | Stronger specification of mechanics and level progression; turning general ideas into concrete player actions, controls, conditions, and screen requirements. The designs remain pre-production artifacts, not a built arena game. |

### Observed elapsed time

The review covers **10 calendar days inclusive**, with recorded project activity on **8 dates**. That is the span between the first and latest chat records, not eight full study days. The logs do not measure your independent study hours or how long it took to understand each topic.

## What you appear to have learned or practiced

These are conclusions from the questions, decisions, and revisions in the chats—not a formal test of independent skill.

### Game-design fundamentals

- **Player journey and game loop:** You moved from asking for screens to asking what the player does, what happens next, how the team progresses, and how the game ends.
- **Mechanic-to-rule thinking:** You increasingly defined what powers, obstacles, clues, timers, and rescue actions actually do, rather than relying on theme or appearance alone.
- **Collaboration design:** You repeatedly returned to shared clues, individual responsibilities, helping a fallen teammate, and making the finale depend on team coordination.
- **Engagement and fairness:** You asked whether the game would be fun, satisfying, replayable, and fair, and considered timer tuning and ways to prevent a teammate from becoming a blocker.
- **Scope and feasibility:** You asked for estimates, wanted a medium-effort POC, and requested visuals that would be easy to implement rather than unnecessarily elaborate.

### Visual and documentation workflow

- You recognized that polished screens are not a substitute for a clear gameplay design.
- You shifted toward functional wireframes, flowcharts, and player-stage diagrams before final visual treatment.
- You became more precise about separate screens, text density, controls, character/NPC presence, and file naming.
- You practiced limiting changes to the specific parts of a design you wanted updated.

### Technical awareness

- The POC discussions exposed you to configuration, frontend/backend setup, and local versus hosted services.
- You encountered multiplayer state, puzzle assignment, testing, and UI bug-fixing as parts of game development.
- You identified concrete implementation failures and asked for fixes or verification.
- The codebase and assistant-led fixes do not establish how much you can independently write or explain; that would need a practical skills check.

## How your improvement appears

- **From broad requests to testable requirements:** Early chats include beginner setup questions and general improvements. Later chats specify player counts, puzzle distribution, clue privacy, stage order, power behavior, failure conditions, controls, and visual constraints.
- **Better use of feedback:** After your senior said the screens looked like an application, you explored more game-like visuals. After the senior recommended functional behavior diagrams, you moved toward low-detail wireframes and explicitly prioritized gameplay requirements before visual polish.
- **More deliberate concept iteration:** You explored a text-based mystery, visual puzzle variations, civilization survival, a cooperative treasure hunt, two-team competition, and an impostor role; you also revised or removed ideas that did not fit.
- **Clearer implementation awareness:** You increasingly asked for designs and mechanics that could be built within a manageable scope.
- **Current limitation:** The game scope and final rules still need to be frozen before implementation. This progress shows stronger game-design and product thinking, but does not by itself prove professional-level programming skill.

## Estimated course time to reach your current knowledge

**Scenario:** You join a private game-development training centre as a complete fresher, attend a structured full-time course, and practice about **6–8 hours per day**. Based on the knowledge demonstrated in these chats—game concept development, core-loop and mechanic planning, player flows, wireframes, and pre-production requirements—a reasonable estimate is **20–30 training days**, or about **4–6 weeks** at five days per week.

This estimate is for reaching a comparable **design and planning level**, not independently programming the entire game. Your ten-day progress included AI-assisted discussion and design iteration, and you began with an existing browser POC. A course centre would also spend time teaching fundamentals and giving you exercises, so ten calendar days of chat activity should not be treated as equal to ten full classroom days.

| Course outcome | Approximate time from a complete beginner | What is included |
|---|---:|---|
| Reach your current **game-design/pre-production knowledge** | **20–30 full-time training days** | Game concept, core loop, player roles, mechanics, stage flow, wireframes, requirements, and basic feasibility planning. |
| Independently build a comparable **multiplayer game prototype** | **About 90–180 full-time training days** | Programming and engine foundations, implementation, multiplayer state, abilities, level progression, testing, and iteration. This is a separate, much larger outcome than the design knowledge shown in the chats. |

These are approximate learning estimates, not guarantees. Your pace would depend on the instructor, course quality, prior computer/programming experience, practice outside class, and how much of the work you complete independently.

## Recommended next steps

1. Freeze a one-page Phase One brief: team sizes, objective, exact stage order, allowed abilities, timer/failure rules, and one clear win condition.
2. Decide whether the impostor mechanic is in Phase One. If yes, specify how the impostor wins and loses and how the other players can detect or counter them; otherwise defer it.
3. Prototype one 2D stage and its controls before designing every level in detail.
4. Playtest with a small group. Record where players hesitate, whether they cooperate, and whether both teams understand the rules.
5. Keep a learning log with dates, practice hours, what you did without assistance, and what you can explain. That will make a future skill-growth timeline more reliable than file dates alone.

## Bottom line

The chats show progress from beginner setup and broad UI/game questions toward structured game design: clearer loops, team roles, mechanics, fairness, stage flow, and implementation constraints. Your current new-game work is at the **game-design and pre-production stage**, alongside an earlier browser POC. For a complete fresher at a full-time private course centre, a reasonable estimate to reach comparable design knowledge is **20–30 training days**. Independently building a comparable multiplayer prototype would take much longer—approximately **90–180 training days**.
