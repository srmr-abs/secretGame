# ABS Treasure Hunt: Edge Cases and Loopholes

**Source reviewed:** the screens in `design/wireframes/finalGameFlowchart/` only (the code and older wireframes were not used).

**Note:** This document records both confirmed design decisions and open questions inferred from the screens. The Lobby decisions below reflect the behavior you specified; any item marked **Recommendation** still needs confirmation.

---

## 🔴 Critical (fix first)

### 1. Bridge (Stage 3): a player can reach the other team's bridge
- Stage 2 has "BLUE ONLY / RED ONLY" gates. Stage 3 has nothing equivalent.
- The two bridge lanes have no fence, wall or invisible barrier between them. A red player (Kiran) is shown standing at the end of the blue bridge, next to the blue plate.
- A rival could hold the other team's lever, stand on their plate, or walk onto their bridge and sabotage it.
- **Fix:** give every lane, lever and plate a team owner. Block the opposing team from interacting with them or entering the lane.
- **Status: applied to the Stage 3 screen.** Lever and plate rings, labels and flags are team-coloured. Rail fences with team-only gates (rival gets a ✕) seal each lane from the shared power bay. A fence also splits the east bank so each plate is on its own side. Kiran (red) moved to the red side. The Sticky Trap pickup is mirrored for the blue side.

### 2. The lever needs a protected interaction area
- Without protection, a power-up or another player could interfere with the lever and drop the bridge while teammates are crossing.
- **Decision / fix:** When a player engages a lever, a shield appears around the lever area. While it is active, another player cannot use the same lever, and power-ups cannot affect the lever or its holder at the lever.
- **Reason:** The shield prevents contested lever use and power-up interference while the bridge is being held.

### 3. Small teams cannot cross the bridge
- The bridge normally needs one player to hold the lever while another crosses to press the plate.
- Starting with fewer than 3 per team could make the bridge stage impossible. A team reduced to 2 after a disconnect can still continue using the two-player bridge rule; a team below 2 loses when a reconnect timer expires.
- **Decision / fix:** require at least 3 players per team to start, then use the reduced-crew rules if a disconnect leaves 2 active players.
- **Status: applied to the lobby screen.** The "per team" minus button is disabled at 3, with a "MIN 3 PER TEAM" tag. "SET SAIL" shows "WAITING FOR BOTH CREWS · MIN 3 EACH". The gameplay overview documents that the minimum applies only when starting the match.

### 4. A disconnected player blocks the team
- The lever, plate, map pieces and treasure hands all need every player.
- If someone leaves, loses connection or goes AFK, the team cannot progress. If they hold a map piece, that piece is lost for good.
- **Fix:** a 60 second reconnect window, then the game adapts to the players who are left. There is no bot.
- **Status: rules decided; reconnect behavior and 2-player variants are documented in the gameplay overview wireframes. Detailed gameplay screens stay focused on play rather than explanatory rule labels. Dedicated UI states for a timely return, 60-second expiry, late return, and safe-moment scale-up are not drawn yet.**

**Final rules**
1. **Minimum 3 players per team applies only to starting the match.** After the match starts, a team may continue with 2.
2. **0–60 s, reconnecting:** the disconnected character freezes in place and is invulnerable. Only their own team sees "RECONNECTING 0:60". Race timers keep running. Anything that needs all 3 players (for example "HANDS 3/3") waits.
3. **The player returns within 60 s:** they resume their own slot and nothing changes.
4. **60 s expires with the player still away:** the team's active count drops by one and every stage uses the smaller-crew rules below. The team sees "CREW 2/3".
5. **The player returns after 60 s:** they rejoin their own slot straight away. The rules scale back up at the next safe moment, when nobody is holding a lever, plate or switch.
6. **A team with fewer than 2 active players loses.** The check runs when a 60 s timer expires. If the team would be below 2 at that moment, the game ends and the opponent wins. If a player comes back before then, play continues.
7. **Both teams below 2 at once:** the team whose 60 s timer expired first loses. (Proposed by me, not yet confirmed.)

**Rules with 2 active players**

| Stage | Rule with 2 players |
|---|---|
| 3 Bridge | One player holds the lever. The other crosses and presses the plate. Then the lever is free and the holder runs. |
| 4 Map clues | The map is re-split into 2 pieces, one per player. |
| 5 Cave maze | One player holds the switch while the other moves. |
| 6 Floating stones | No change. |
| 7 Treasure | HANDS 2/2, with a longer unlock time (7 s instead of 5 s) so a smaller crew does not get an easier win. |

**Other rules**
- A disconnected player keeps their powers, which expire on their normal timers. Teammates cannot use them.
- The victory screen shows "VICTORY · 2 OF 3" instead of "ALL 3".
- The lobby tag reads "MIN 3 TO START".

---

## 🟠 Edge cases by screen

### Lobby (Screen 00)

#### 1. Uneven teams at match start
- **Decision / fix:** The host may press **SET SAIL** when each team has at least 3 players; teams do not have to be equal. For example, Blue 4 vs. Red 3 is allowed, while Blue 3 vs. Red 2 is not.
- **Reason:** Three players is the minimum needed per team to start. It is a minimum, not an equal-team-size requirement.

#### 2. Team switching, full teams, and simultaneous joins
- **Decision / fix:** Keep one invite link for everyone. Players may switch teams in the lobby before the match starts, but team switching is locked once the match begins.
- If the selected team is full, reject the switch, keep the player on their current team, and show **TEAM IS FULL**. They may choose the other team if it has a free slot.
- **Recommendation for a simultaneous last-slot race:** Reserve the last slot atomically on the server. The first switch request accepted by the server gets the slot; reject the other request with **TEAM IS FULL** and leave that player on their current team.
- **Reason:** Lobby switching lets players balance teams before play, while a server-ordered capacity check prevents overfilling and gives simultaneous requests a predictable outcome.

#### 3. Host leaves
- **Decision / fix:** When the host leaves the game, the next player who joins that game becomes the host.
- **Reason:** This follows the specified host handoff order and makes it clear who receives host controls after the departure.

#### 4. Duplicate player names
- **Decision / fix:** The first player to join with a name keeps it. A later player who enters the same name must choose another name and sees **PLAYER NAME ALREADY EXISTS**.
- **Reason:** Names remain unique within the lobby, so players can identify one another without the game silently renaming the first player.

### Stage 1 and 2: Power-up rules

#### 1. Individual power-up ownership
- **Rule:** Power-ups are tracked for each player individually and appear in that player's own HUD; they are not shared or counted as a team inventory.
- **Pickup race:** If multiple players touch the same physical pickup at once, the server awards it to the first valid pickup request. Each player's resulting inventory remains separate.
- **Reason:** This makes ownership clear and prevents one pickup from being granted unpredictably to multiple players.

#### 2. Individual two-minute expiry
- **Rule:** The two-minute fade timer starts when that player collects the power-up. When time expires, it fades from that player's inventory only; it does not expire for the whole team.
- **Reason:** Each player has their own collection and use window, independent of teammates.

#### 3. Friendly fire
- **Rule:** Friendly fire is enabled. Web and Sticky Trap can affect teammates as well as opponents.
- **Reason:** Powers can be used against any player, so teammates need to coordinate before using them.

#### 4. Shield protection
- **Rule:** While a player's Shield is active, both Web and Sticky Trap are blocked and have no effect on that player, whether used by a teammate or an opponent.
- **Reason:** Shield protects against both disabling and slowing effects.

### Stage 3: Bridge (resolved rules)

#### Lever protection
- When a player engages a lever, a shield appears around the lever area.
- Only the current holder can use that lever. Other players cannot touch or take it while occupied, and power-ups cannot affect the lever area.

#### Pressure plate and crossing order
- One player holds the lever while a teammate crosses to the pressure plate at the opposite end.
- The bridge remains up while the teammate is standing on the pressure plate. The lever holder may then release the lever and run across; the lever holder is the last player to cross.
- **LEVER FREE · RUN** means the pressure plate is holding the bridge up, so the former lever holder can cross.

#### Rope rescue
- The normal rescue sequence does not cause the rescuer to fall.
- If the rescuer does fall, the next available teammate can take over the rescue.

### Stage 4: Fragmented map clues
- **Rule:** The teams start from different points and receive different maps; both teams will not get the same map.
- **Reason:** Distinct starting points give each team its own map and route, so neither team can copy the other's map solution.

### Stage 5: Cave maze
- **Entry and movement:** No teammate needs to hold a switch. Each player can enter and move through the maze independently.
- **Doors:** The orange hex is a door, not lava. Players use doors to move to the next hexagon; the maze contains multiple doors.
- **Team routes:** Both teams have different starting points, but they can follow each other at least during the initial part of the maze.
