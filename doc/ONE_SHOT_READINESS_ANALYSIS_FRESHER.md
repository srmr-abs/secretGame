# ABS Treasure Hunt: Fresher-Friendly Readiness Guide (Phase 1 = எல்லா 7 Stages, Basic Version)

**Date:** 2026-12-08
**இது யாருக்காக:** Game development அனுபவம் இல்லாத, games அதிகம் விளையாடாத ஒருத்தருக்காக.
**Original (technical) document:** `doc/ONE_SHOT_READINESS_ANALYSIS.md`. அதுல உள்ள எல்லா points-உம் இங்க எளிமையா விளக்கப்பட்டிருக்கு. Original-ஐ மாத்தல.

> **இந்த document-ஐ எப்படிப் படிக்கணும்?**
> 1. **பகுதி 0** (Phase திட்டம்) படிங்க. இதுதான் அடிப்படை.
> 2. **பகுதி 1 (game என்ன)** மற்றும் **பகுதி 2 (Glossary)** படிங்க. புது வார்த்தை வந்தா இங்க திரும்ப வாங்க.
> 3. **பகுதி 4** உங்களுக்கு மிக முக்கியம். Phase 1-க்கு என்ன முடிவு எடுக்கணும், ஒவ்வொன்னுக்கும் ஒரு எளிய default இருக்கு.
> 4. **பகுதி 5** என்பது Phase 2, 3, 4 improvements list.

---

## பகுதி 0: Phase திட்டம்

### Phase என்றால் என்ன?

| Phase | நோக்கம் | எளிய விளக்கம் |
|---|---|---|
| **Phase 1** | **முழு game, basic version** | Lobby முதல் Victory வரை **7 stages-உம்** வேலை செய்யணும். அழகு, sound, ஆழமான விதிகள் இல்லாம. "முதல்ல இருந்து கடைசி வரை விளையாட முடியணும்", அவ்வளவுதான் |
| **Phase 2** | **Game feel / Polish** | Game விளையாட நல்லா இருக்கணும். Art, animation, sound, mobile |
| **Phase 3** | **நம்பகத்தன்மை (Fairness & Robustness)** | Lag, ஏமாற்று, disconnect, பெரிய teams ஆகியவற்றை சரியா கையாளுதல் |
| **Phase 4** | **Engagement** | Player திரும்பத் திரும்ப விளையாட வைக்கிற அம்சங்கள் (rematch, profile, புது maps) |

### Phase 1-ல என்ன இருக்கும்? (ஒரே பார்வையில்)

| பகுதி | Phase 1-ல இருக்கும் ✅ (basic) | பின்னாடி ⏭️ |
|---|---|---|
| Lobby | Create, invite link, join, name, team, Start, host handoff, error messages | Swipe-to-switch, அழகான animations |
| Stages | **Stage 1 முதல் 7 வரை எல்லாம்**, எளிய வடிவத்துல | ஆழமான விதிகள், புது variations |
| Movement | Top-down, 4 திசை நடை. Jump/Climb/Swim *விதிகளா* இல்ல. அவை stage design-ல இயல்பா நடக்கும் | உண்மையான Jump arc, Swim animation |
| Power-ups | Web, Shield, Sticky Trap (எளிய விதிகள்) | ஆழமான interactions, புது power-ups |
| Multiplayer | Server authoritative, 2 teams, real-time | Lag compensation, anti-cheat hardening |
| Disconnect | 60 s freeze, token-ஆல் மீட்பு, குறைஞ்ச crew விதி | அழகான overlays, late-return scale-up |
| Team தொடர்பு (Stage 4) | எளிய team text chat | Quick phrases, voice |
| Ending | Treasure unlock → Victory screen → Back to Lobby | Play Again vote, loser screen, stats |
| Device | Laptop/Desktop browser + keyboard | Mobile / touch |
| Art / Audio | Placeholder (வண்ண வடிவங்கள்), audio இல்ல | Final art, music, sound |

> **முக்கிய கொள்கை:** Phase 1-ல **ஒவ்வொரு stage-க்கும் ஒரே ஒரு எளிய விதி** எடுப்போம். எல்லா edge cases-ஐயும் இப்ப தீர்க்க வேண்டாம். "Start முதல் End வரை போக முடியுதா?" என்பதே இலக்கு.

---

## பகுதி 1: இந்த Game என்ன? (எளிமையா)

இது **2 teams (Blue vs Red) போட்டி போடுற treasure hunt race**. ஒவ்வொரு team-லயும் 2–3 players. யார் முதல்ல 7 stages முடிச்சு treasure திறக்கிறாங்களோ அவங்க ஜெயிப்பாங்க.

### 7 stages சுருக்கமா

| Stage | என்ன நடக்கும் (எளிய விளக்கம்) | யார் யாரோட இருக்காங்க |
|---|---|---|
| 1 | தொடக்கம். Power-ups எடுத்து நடந்து போறது | இரண்டு teams-உம் ஒரே இடத்துல |
| 2 | Gates/தடைகள். Teammates சேர்ந்து திறக்கணும் | ஒரே இடத்துல |
| 3 | Bridge. ஒருத்தர் lever பிடிக்கணும், மத்தவங்க கடக்கணும். விழுந்தா காப்பாத்தணும் | ஒவ்வொரு team-க்கும் தனி lane |
| 4 | ஒவ்வொருத்தருக்கும் ஒரு map துண்டு. பேசி சேர்த்து வழி கண்டுபிடிக்கணும் | ஒவ்வொரு team-க்கும் தனி map |
| 5 | Maze (cave). மேல இருந்து பார்க்கிற view. கதவுகள், dead ends | தனி entrances, பின்னாடி சேரும் |
| 6 | தண்ணீர்ல floating stones மேல நடக்கணும். Stones விரிசல் விட்டு மூழ்கும் | ஒரே field, பகிரப்படும் |
| 7 | படகை சரி பண்ணி, treasure எடுத்து, திறக்கணும் | பகிரப்பட்ட தண்ணீர், ஒரே treasure |

**Game-ஓட தனித்தன்மை:** எல்லா stage-லயும் **teamwork தேவை**, மற்றும் **எதிர் team-ஐ power-ups வச்சு தடுக்கலாம்**.

---

## பகுதி 2: Glossary (புது வார்த்தைகள் விளக்கம்)

### Game design வார்த்தைகள்

| வார்த்தை | அர்த்தம் | எளிய உதாரணம் |
|---|---|---|
| **Top-down view** | மேல இருந்து கீழ பார்க்கிற camera | Map-ஐ மேல இருந்து பார்க்கிற மாதிரி. Character 4 திசையும் போவான் |
| **Side-scroller** | பக்கவாட்டுல இருந்து பார்க்கிற view. இடது/வலது மட்டும் | Mario மாதிரி. Jump பண்ணலாம் |
| **3/4 view** | லேசா சாய்வா மேல இருந்து பார்க்கிறது | பல RPG games |
| **HUD** | Screen-ல எப்பவும் தெரியுற தகவல் | Cricket score board மாதிரி |
| **Power-up** | எடுத்தா தற்காலிகமா சிறப்பு சக்தி தர்ற பொருள் | Web, Shield |
| **Cooldown** | ஒரு சக்தியை பயன்படுத்தினதும் மறுபடி பயன்படுத்த காத்திருக்கணும் | 5 வினாடி கழிச்சுதான் அடுத்த Web |
| **Spawn point** | Player/பொருள் தோன்றுற இடம் | Game ஆரம்பத்துல நீங்க நிக்குற இடம் |
| **Respawn** | திரும்பத் தோன்றுதல் | விழுந்தா மறுபடி தொடக்கத்துல தோன்றுவது |
| **Collider** | "இங்க சுவர் இருக்கு" என்கிற கண்ணுக்குத் தெரியாத எல்லை | சுவர் வழியா போக முடியாது |
| **Friendly fire** | சொந்த team-ஐயே தாக்க முடியும் | உங்க Web உங்க teammate-க்கும் படும் |
| **Fog of war** | பார்வை எல்லைக்கு வெளியே இருக்கிறது மறைஞ்சிருக்கும் | Cave-ல கொஞ்ச தூரம்தான் தெரியும் |
| **Vision range** | ஒரு player எவ்வளவு தூரம் பார்க்க முடியும் | "SMALL" = சின்ன வட்டம் |
| **Stalemate / Deadlock** | யாராலயும் முன்னேற முடியாத நிலை | Map மறந்து போச்சு, இரண்டு team-உம் மாட்டிக்கிச்சு |
| **Balance** | எந்த team/சக்தியும் அநியாயமா வலிமையா இல்லாம இருக்கிற நிலை | |
| **Interact key** | பொருளை எடுக்க/lever பிடிக்க ஒரு பொது பொத்தான் | `E` |
| **Lever** | இழுத்துப் பிடிச்சிருந்தா ஏதாவது திறக்கிற கைப்பிடி | Stage 3 bridge |
| **Pressure plate** | அதுமேல நின்னா அழுந்தி ஏதாவது செய்கிற தரை பலகை | Stage 3 |
| **Lane** | ஒரு team-க்கு மட்டும் உரிய பாதை | Blue lane, Red lane |
| **Hex grid** | ஆறு பக்க வடிவங்களால் ஆன நிலப்பரப்பு | Stage 4/5 maps |
| **Tile map** | சின்ன சதுரங்களால் உருவாக்கிய நிலப்பரப்பு | Graph paper |

### Technical வார்த்தைகள்

| வார்த்தை | அர்த்தம் | எளிய உதாரணம் |
|---|---|---|
| **Multiplayer** | பல பேர் வெவ்வேறு கணினியில் ஒரே game விளையாடுறது | |
| **Real-time** | எல்லாம் உடனுக்குடன் நடக்கும் | Football மாதிரி, Chess இல்ல |
| **Server** | எல்லா players-ஐயும் இணைக்கிற நடுவர் கணினி | Cricket-ல umpire |
| **Client** | ஒவ்வொரு player-ஓட browser | |
| **Server authoritative** | Server-தான் உண்மையைத் தீர்மானிக்கும். Client வெறும் request அனுப்பும் | "நான் treasure எடுத்தேன்" என்று client சொல்ல முடியாது |
| **Anti-cheat** | ஏமாற்றுறதைத் தடுக்கிறது | மறைஞ்ச தகவலை hack பண்ணிப் பார்க்கிறது |
| **WebSocket / Socket.IO** | Server ↔ browser இடையே தொடர்ந்து திறந்திருக்கிற இணைப்பு | Phone call மாதிரி |
| **Tick rate** | Server வினாடிக்கு எத்தனை முறை game நிலையைப் புதுப்பிக்கும் | 20 tick = வினாடிக்கு 20 முறை |
| **Latency / Lag** | தகவல் போய் வர ஆகும் தாமதம் | |
| **Protocol** | Server-உம் client-உம் பேசிக்கிற மொழி/விதிகள் | "MOVE x=5 y=3" |
| **Phaser** | Browser-ல 2D games வரைய உதவுற tool | |
| **Deployment / Hosting** | Game-ஐ இணையத்துல எங்க ஓட வைப்பீங்க | Vercel-ல WebSocket game நடக்காது |
| **Placeholder art** | தற்காலிக எளிய படங்கள் | முதல்ல சதுரம், பிறகு அழகான படம் |
| **Acceptance criteria** | "இது முடிஞ்சது" என்று நிரூபிக்கிற சோதனை வாக்கியம் | |
| **Milestone** | சிறு சிறு பகுதிகளா பிரிச்சு கட்டுறது | |

---

## பகுதி 3: தீர்ப்பு (சுருக்கமா)

**ஒரே prompt-ல முழு game-ஐக் கட்டச் சொல்றது இப்ப safe இல்ல.** தேவையானதுல ~55–60% தான் தயாரா இருக்கு.

**நல்லா இருக்கிறது:** screens எப்படி இருக்கும், 7 stages வரிசை, lobby விதிகள், disconnect விதிகள்.

**இல்லாதது (AI ஊகிக்க முடியாதது):**
1. Game நகர்வு எப்படி (camera, movement, எண்கள்)
2. Multiplayer எப்படி வேலை செய்யும்
3. Documents ஒன்னுக்கொன்னு முரண்படுது (குறிப்பா Stage 5 மற்றும் 7)

**தீர்வு:** 7 stages-உம் Phase 1-ல இருப்பதால், **எல்லா stage-க்கும் ஒரு எளிய முடிவை இப்பவே எடுக்கணும்** (பகுதி 4). பிறகு **build-ஐ milestones-ஆ பிரிக்கணும்** (பகுதி 6). Phase 1-ஐ ஒரே prompt-ல கட்டச் சொல்ல வேண்டாம்.

### Readiness scorecard (எளிய மொழியில்)

| பகுதி | நிலை | பொருள் |
|---|---|---|
| Screens, வடிவமைப்பு | 🟢 நல்லது | 12 screens தெளிவா இருக்கு |
| 7 stages ஓட்டம், வெற்றி விதி | 🟢 நல்லது | |
| Lobby, team விதிகள் | 🟢 நல்லது | |
| Disconnect விதிகள் | 🟡 பரவாயில்ல | 3 players-னு மட்டும் எழுதப்பட்டிருக்கு |
| Power-ups | 🟡 பாதி | எண்கள் இல்ல |
| Stage 3–7 விதிகள் | 🟠 பலவீனம் | முரண்பாடுகள் அதிகம் |
| Movement, controls | 🔴 இல்ல | Camera-ஓட controls பொருந்தல |
| Level data | 🔴 இல்ல | படங்கள் மட்டும்தான் |
| Multiplayer tech plan | 🔴 இல்ல | |
| Art, audio | 🔴 இல்ல | Phase 1-ல placeholder |
| "முடிஞ்சது" சோதனை | 🔴 இல்ல | பகுதி 4.4-ல எழுதியிருக்கேன் |
| Repo சுத்தம் | 🟠 ஆபத்து | பழைய game-ஓட code கலந்திருக்கு |

---

## பகுதி 4: Phase 1-க்கு எடுக்க வேண்டிய முடிவுகள்

> **முக்கிய யோசனை:** ஒவ்வொரு குழப்பத்துக்கும் **"எளிய default"** கொடுத்திருக்கேன். நீங்க "சரி" சொன்னா அதையே எடுத்துக்கலாம். Phase 1 வேலை செய்தபிறகு Phase 2+ ல மாத்திக்கலாம்.
>
> ⚠️ Stage 2–7 விவரங்களுக்கு நான் எடுத்த மூலம்: edge-cases document, sunburst flows, மற்றும் screen text. Default-கள் **என் எளிமைப்படுத்தல்கள்**. உங்க நோக்கத்துக்கு மாறா இருந்தா சொல்லுங்க.

### 4.1 எல்லா stage-க்கும் பொதுவான முடிவுகள்

#### ① Camera மற்றும் நகர்வு (G1, C8)
- **பிரச்சனை:** Controls-ல "இடது/வலது, jump, climb" மட்டும் இருக்கு (side-scroller போல). ஆனா screens மேல இருந்து பார்க்கிற view.
- **எளிய default:** **எல்லா stage-உம் top-down.** 4 திசையில (W A S D / அம்பு) நடக்கும். **Jump/Climb தனி பொத்தான் இல்ல.** கல்லுமேல ஏறுறது, பாலத்துல நடக்கிறது எல்லாம் வெறும் நடைதான்.
- **எண்கள்:** நடை வேகம் ≈ 200 px/s. Players ஒருத்தரை ஒருத்தர் தடுக்க மாட்டாங்க.

#### ② Interact key (G2)
- **எளிய default:** ஒரே பொத்தான் **`E`**. பொருள் எடுக்கிறது **தானா** (auto). Lever, treasure, படகு பாகம் பொருத்துறது, இவற்றுக்கு `E`. Web = `Q`, Shield = `R`, Sticky Trap = `F`, Stage 4 map மறுபடி பார்க்க = `M`, Chat = `Enter`. (பரிந்துரை மட்டும்.)

#### ③ Tech stack மற்றும் hosting (G4)
- **எளிய default:**
  - Game வரைய: **Phaser** (React-க்குள் வைக்கலாம்)
  - Server: **Node.js + Socket.IO** (repo-ல ஏற்கனவே இருக்கு)
  - **Server authoritative:** positions, pickups, வெற்றி எல்லாம் server தீர்மானிக்கும்
  - Tick rate: **வினாடிக்கு 20**
  - Hosting: **ஒரே long-running Node server** (Vercel/serverless வேண்டாம்)
  - Device: **Laptop browser + keyboard மட்டும்**, landscape 16:9

#### ④ பழைய code என்ன பண்றது (Repo risk)
- **பிரச்சனை:** `src/`, `server/`, `README.md` எல்லாம் **வேற game** (The Great Secret Unlock). AI குழம்பும்.
- **எளிய default:** பழைய code-ஐ `archive/`-க்கு நகர்த்தவும் (அல்லது git branch-ல வச்சு main-ல நீக்கவும்). Express + Socket.IO அமைப்பை மறுபயன்பாடு பண்ணலாம்.
- `design/01-*.png … 14-*.png`, பழைய wireframes → `design/archive/`. `finalGameFlowchart/` மட்டுமே உண்மை மூலம்.
- `GAME_DEVELOPMENT_LEARNING_JOURNEY.md`, `GAME_DEV_IMPROVEMENT_REPORT.md` AI-க்குக் கொடுக்க வேண்டாம்.
- `.next/`, `test-results/` git-ignore ஆகியிருக்கணும்.

#### ⑤ Team அளவு (G7)
- **எளிய default:** **ஒரு team-க்கு அதிகபட்சம் 3.** Start-க்கு குறைந்தது மொத்தம் 3 (ஏற்கனவே உள்ள விதி). Uneven (3 vs 2) அனுமதி.
- **Formula (எல்லா stage-க்கும்):** `N` = active players. Map pieces = N, hands = N, unlock time = 3 பேருக்கு 5 s, 2 பேருக்கு 7 s. Team-ல 2-க்கும் குறைவா ஆனா அந்த team தோற்கும் (60 s கழிச்சு).

#### ⑥ Progress bar (G10)
- **எளிய default:** **Stage முடிஞ்சதும் மட்டும்** ஒரு படி முன்னேறும். Stage-க்குள்ள தூரம் கணக்கு இல்ல.

#### ⑦ Match timer / stalemate (G9, C11)
- **எளிய default:** முழு match-க்கும் **30 நிமிட** limit. முடிஞ்சா அதிக stages முடிச்சவங்க ஜெயிப்பாங்க. சமம்னா draw.
- Stage 4-ல map மறந்து stalemate ஆகாம இருக்க: **`M` அழுத்தி தன் map துண்டை மறுபடி பார்க்கலாம் (30 s cooldown).**

#### ⑧ Level layouts (G5)
- **எளிய default:** **AI 7 stages-க்கும் எளிய layout-ஐ வடிவமைக்கட்டும்.** ஒவ்வொரு stage-க்கும் ஒரு JSON file (`levels/stage1.json` … `stage7.json`). பின்னாடி மாத்தலாம்.

#### ⑨ எண்கள் (G6): ஒரே `constants.json`
Code-குள்ள எங்கயும் எண் எழுதக்கூடாது. Starter guess:

| பொருள் | Starter மதிப்பு |
|---|---|
| நடை வேகம் | 200 px/s |
| Web: நேரம் / தூரம் / Cooldown | 3 s / 300 px (நேரா சுடுவது, ஒருத்தர்) / 5 s |
| Shield நேரம் | 5 s. Web, Sticky Trap இரண்டையும் தடுக்கும் |
| Sticky Trap | தரையில் வைக்கலாம். 30 s இருக்கும். ஆரம் 40 px. 50% slow, 3 s. சொந்த team-க்கும் படும் |
| Power-up காலாவதி | 2 நிமிடம் (ஏற்கனவே இருக்கு) |
| ஒரு வகை power-up | 1 மட்டும் வைக்கலாம். ஏற்கனவே இருந்தா புதுசு எடுக்காது |
| Pickup மறுபடி தோன்றுதல் | இல்ல. ஒரு முறை மட்டும் |
| Reconnect | 60 s (ஏற்கனவே இருக்கு) |
| Map fade | 5 s (ஏற்கனவே இருக்கு) |
| Treasure unlock | 3 பேருக்கு 5 s, 2 பேருக்கு 7 s (ஏற்கனவே இருக்கு) |
| Match limit | 30 நிமிடம் |

#### ⑩ Settings, Host, Labels (C9, C10, C13, G12)
- **C9 Settings:** எல்லா stage-லயும் இருக்கும். **Game-ஐ pause பண்ணாது.** Controls per-player மட்டும்.
- **C13 Host:** **join வரிசையில அடுத்தவர்** host ஆவார். (நோக்கம் இதுதான்னு நம்புறேன். உறுதி பண்ணுங்க.)
- **C10 / G12 Labels:** ஒவ்வொரு label-க்கும் ஒரு வரி definition (கீழ் அட்டவணை). 

| Label | பொருள் |
|---|---|
| OPEN | அந்த gate/bridge/lane இப்ப கடக்க முடியும் |
| FREE / PRESSED | Plate-ல யாரும் இல்ல / யாரோ நிற்கிறாங்க |
| BLOCKED | இப்ப கடக்க முடியாது |
| SLOWED | Sticky Trap-ஆல மெதுவா போறீங்க |
| SHIELDED | Shield இயங்குது |
| CRACKING! / SUNK | கல் விரிசல் விடுது / மூழ்கிடுச்சு |
| ROTTEN | அழுகிய படகு பாகம். பயன்படாது |
| SEARCH | அந்த இடத்துல பாகம் தேடலாம் |
| RIVALS CLOSE | எதிர் team treasure-க்கு அருகில் இருக்கு (எச்சரிக்கை மட்டும்) |

### 4.2 Stage-by-stage Phase 1 விதிகள் (எளிய வடிவம்)

> இவை Phase 1-ஓட "basic version". ஒவ்வொன்னும் **இது முடிஞ்சதும் அடுத்த stage திறக்கும்** என்ற ஒரே விதியைக் கொண்டது. Stage முடிஞ்சதும் team முழுக்க ஒன்னா அடுத்த stage-க்குப் போகும் (G13). ஒரு player தனியா ஓடிப்போக முடியாது.

| Stage | Phase 1 எளிய விதி |
|---|---|
| **1** | Players ஒரே field-ல. Power-ups auto-எடுக்கலாம். Team முழுக்க exit-ஐ அடைஞ்சா முடிவு. எதிரி மேல Web, Sticky Trap பயன்படுத்தலாம். |
| **2** | Gate-ஐத் திறக்க, தேவையான teammates `E` அழுத்திப் பிடிக்கணும் (N பேர்). திறந்ததும் முழு team கடந்தா முடிவு. |
| **3** | ஒவ்வொரு team-க்கும் தனி lane (எதிரி lane-ல நுழைய முடியாது). **ஒருத்தர் lever-ல `E` பிடிச்சிருந்தா** bridge தெரியும். விட்டா bridge மறையும். மேல நடக்கிறவர் விழுவார். Plate: யாரோ ஒருத்தர் மேல நின்னாதான் bridge திறக்கும் (3 பேர் இருந்தா; 2 பேர்னா lever மட்டும்). Lever பிடிச்சவர்மேல power-ups படாது. **விழுந்தவர் 3 s கழிச்சு bridge ஆரம்பத்துல respawn.** Rope rescue Phase 2. |
| **4** | N பேர் இருந்தா map N துண்டா பிரிக்கப்படும். ஒவ்வொருத்தருக்கும் ஒரு துண்டு. **அந்த player-க்கு மட்டும்** server அனுப்பும். 5 s காட்டி மறையும். `M` அழுத்தி மறுபடி பார்க்கலாம் (30 s cooldown). **Team text chat** (`Enter`), team-க்குள் மட்டும், 100 எழுத்து வரை. எல்லா துண்டுகளையும் சேர்த்துப் பார்த்தா Stage 5 maze-க்கான வழி தெரியும். அந்த வழியை Stage 5-ல நடக்கணும். Stage 4 முடிவு = எல்லாரும் Stage 4 exit-ஐ அடையுறது. |
| **5** | **ஒரே maze, 2 entrances** (C3), தொடக்கத்துல தனித்தனி, நடுவுல சேரும். **Switch இல்ல** (C1). **Lava இல்ல** (C2). கதவுகள் தொட்டா தானா திறக்கும். Dead end வெறும் தடை. Maze-ல ஒரு Shield pickup. **Vision: ஒவ்வொரு player-க்கும் சின்ன வட்டம், team முழுக்க பகிரப்படும்** (C4). எதிரி உங்க team-ஓட vision-க்குள் இருந்தா மட்டும் தெரிவான். Server மற்றவங்க position-ஐ அனுப்பவே செய்யாது. |
| **6** | ஒரே field. தண்ணீர் மேல நடக்க முடியாது (விழுந்தா 3 s கழிச்சு கடைசி கல்/ஆரம்பத்துல respawn). கற்கள் மேல நடந்தா போதும், jump இல்ல. **கல்மேல யாரோ நின்னு 4 s ஆனா CRACKING! ஆகும். 2 s கழிச்சு SUNK. 10 s கழிச்சு மறுபடி தோன்றும்.** ஒரு கல்லுல எத்தனை பேரும் நிற்கலாம். Exit-ஐ அடைஞ்சா முடிவு. |
| **7** | **C5 தீர்வு: "4 பாகங்களைத் தேடு, வரிசைப்படி பொருத்து" (screen 07-ஓட வடிவம்).** ஒவ்வொரு team-க்கும் தனி படகு, 0-ல இருந்து தொடக்கம். ஒருத்தர் ஒரு நேரத்துல ஒரு பாகம் மட்டும் எடுக்கலாம். ROTTEN பாகம் எடுத்தா பயன்படாது, தானா கீழே போடப்படும். 4 பாகமும் பொருத்தினா படகு தானா treasure-க்குப் போகும் (steering இல்ல). Treasure அருகே N பேரும் `E` பிடிச்சா (5 s/7 s) unlock. ஒருத்தர் விட்டா progress 0. **C12: எதிரி தலையிட முடியாது (power-ups தவிர). முதல்ல unlock முடிச்சவர்கள் வெற்றி. ஒரே tick-ல இரண்டு பேர்னா server-க்கு முதல்ல வந்த message வெற்றி.** |

#### Power-ups அடிப்படை விதிகள் (G23 எளிமைப்படுத்தல்)
- Shield + Web ஒரே நேரத்துல: Shield இருந்தா Web படாது.
- Bridge/Stone மேல Sticky Trap வைக்க முடியாது.
- Frozen அல்லது disconnected player power-up பயன்படுத்த முடியாது.
- Stage 4 map fade நேரத்துல power-ups வேலை செய்யும்.
- ஏற்கனவே படிந்த Web, lever பிடிச்சா cancel ஆகாது. Lever பிடிக்கும் *முன்* shield விதி மட்டுமே பாதுகாக்கும்.

#### Interaction matrix (G14): யார் எதை பகிர்றாங்க

| Stage | எதிரியை பார்க்கலாமா | எதிர் மேல power | பகிரப்படுவது |
|---|---|---|---|
| 1, 2 | ஆம் | ஆம் | முழு field |
| 3 | lane-க்கு வெளியே இல்ல | இல்ல (lane தனி) | எதுவும் இல்ல |
| 4 | தனி maps | இல்ல | எதுவும் இல்ல |
| 5 | Vision-க்குள் மட்டும் | ஆம் | நடு maze |
| 6 | ஆம் | ஆம் | கற்கள் |
| 7 | ஆம் | ஆம் | தண்ணீர், treasure |

### 4.3 மீதமுள்ள gaps, Phase 1 எளிய விதி

| ID | விஷயம் | Phase 1 எளிய விதி |
|---|---|---|
| G11 | Missing screens | Join/name entry, TEAM IS FULL, NAME EXISTS, "RECONNECTING 0:60" எளிய overlay, loser-க்கும் அதே Victory screen. மத்தது பின்னாடி |
| G15 | Stage 4/5 map data | **இரண்டு fixed maps** (ஒவ்வொரு team-க்கும் ஒன்று, வேற வேற), Stage 5 maze-ல இதே வழிகள் இருக்கும். Random maps பின்னாடி |
| G16 | Stage 5 maze | Hex வடிவம் **படத்துக்கு மட்டும்**. நடை இயல்பான free movement + சுவர் collider |
| G17 | Stage 6 stones | மேல 4.2-ல உள்ளபடி, scripted |
| G18 | Stage 7 | மேல 4.2-ல உள்ளபடி |
| G19 | Coins/Diamonds | 1,250 coins + 12 diamonds fixed text. சேமிக்கப்படாது |
| G20 | Play Again | Phase 1-ல "Back to Lobby" மட்டும். Invite link தொடரும் |
| G21 | Reconnect identity | Browser localStorage-ல token. 60 s-க்குள் திரும்பினா அதே இடம். வேற device-ல முடியாது. Match தொடங்கினப்புறம் புதுசா join முடியாது. நானே வெளியேறினா 60 s கணக்கு இல்ல, உடனே இடம் காலி |
| G22 | Rule 7 (இரு team-உம் < 2) | முதல்ல timer முடிஞ்ச team தோற்கும் |
| G24 | Audio | Phase 1 silent |
| G25 | Accessibility | நிறத்தோட "BLUE/RED" எழுத்தும் காட்டணும். Name: 3–12 எழுத்து, English எழுத்து/எண் மட்டும் |

### 4.4 Phase 1 முடிஞ்சதுன்னு எப்படித் தெரியும்? (Acceptance criteria)

**Lobby**
1. Game உருவாக்கி invite link பகிரலாம். மற்றவங்க name கொடுத்து சேரலாம்.
2. ஒரே name இருந்தா "PLAYER NAME ALREADY EXISTS", team நிறைஞ்சா "TEAM IS FULL" காட்டும்.
3. குறைந்தது 3 பேர் இருந்தாதான் Start வேலை செய்யும்.
4. Host வெளியேறினா, join வரிசையில அடுத்தவர் host ஆவார்.

**Core**
5. எல்லா players-உம் தங்கள் browser-ல மற்றவர் நகர்வதை நிகழ்நேரத்துல பார்க்கலாம்.
6. Player சுவர் வழியா நடக்க முடியாது.
7. Web எதிரியைத் தொட்டா 3 s நகர முடியாது. Shield இருந்தா படாது.

**Stages**
8. Stage 2: தேவையான N teammates `E` பிடிச்சாதான் gate திறக்கும்.
9. Stage 3: Red player, Blue lane-ல நுழைய முடியாது. Lever விட்டா bridge மறையும், விழுந்தவர் 3 s கழிச்சு respawn.
10. Stage 4: ஒவ்வொரு player-க்கும் வேற map துண்டு. மற்றவங்க துண்டு client-க்கு அனுப்பப்படாது (browser network tab-லயும் இல்ல).
11. Stage 5: எதிரி உங்க vision-க்கு வெளியே இருந்தா அவன் position client-க்கு வராது.
12. Stage 6: ஒரு கல்லுல 4 s நின்னா CRACKING!, பிறகு SUNK, பின்பு மறுபடி தோன்றும்.
13. Stage 7: 4 பாகமும் பொருத்தினாதான் படகு போகும். ROTTEN பாகம் பொருந்தாது.
14. 2 active players இருந்தா treasure 7 s-ல HANDS 2/2-ல unlock ஆகும். 3 பேர்னா 5 s.

**End & Reconnect**
15. முதல்ல treasure திறக்கிற team-க்கு Victory screen. Back to Lobby வேலை செய்யும்.
16. 59 s-ல திரும்பி வந்தவர் அதே இடத்துல தொடர்வார்.
17. Match 30 நிமிடம் தாண்டினா limit விதிப்படி முடியும்.

---

## பகுதி 5: Phase 2, 3, 4 (Player experience மற்றும் Engagement improvements)

Phase 1 வேலை செய்யறதைப் பார்த்த பிறகு இவற்றை வரிசையா எடுக்கலாம்.

### Phase 2: Game feel / Polish (விளையாட நல்லா இருக்கணும்)
- [ ] **Final art:** sprites, animations (placeholder-ஐ மாற்றுதல்)
- [ ] **Audio:** sound effects, background music, mute (G24)
- [ ] **Visual feedback:** hit effect, particles, screen shake, power-up glow
- [ ] **Mobile / touch controls** மற்றும் on-screen buttons, swipe to switch team (G4, G11)
- [ ] **உண்மையான Jump / Climb / Swim** movement (Stage 6 நல்லா உணர)
- [ ] **Rope rescue** முழு விதிகளோட (G8)
- [ ] **Progress bar-ல stage-க்குள் தூரம்** (G10)
- [ ] **Tutorial / first-time hints:** ஒவ்வொரு stage-ம் ஆரம்பத்துல 3 வரி விளக்கம்
- [ ] **Colour-blind mode**, மொழி/localisation (G25)
- [ ] **Settings: volume, controls remap** (C9)

### Phase 3: நம்பகத்தன்மை (Fairness & Robustness)
- [ ] **Lag handling:** interpolation, prediction (G4)
- [ ] **Anti-cheat hardening:** server validation, rate limits
- [ ] **4+ players per team** (G7), புதிய formulas
- [ ] **Reconnect முழு UX:** late-return, crew scale-up, connection-lost screen (G11, G21)
- [ ] **வேற device-ல reconnect** (G21)
- [ ] **Power-up interaction edge cases முழுசா** (G23)
- [ ] **Stalemate hint system:** ரொம்ப நேரம் சிக்கினா hint (G9)
- [ ] **Load testing:** ஒரே நேரத்துல பல matches, hosting scale
- [ ] **Automated end-to-end tests** எல்லா stage-க்கும்
- [ ] **Balance tuning:** playtest பார்த்து எண்களை மாத்துறது (G6)

### Phase 4: Engagement (திரும்பத் திரும்ப விளையாட வைக்க)
- [ ] **Play Again / Rematch vote** (G20), அதே teams தொடர்ந்தா
- [ ] **Player profile, coins, diamonds persist** (G19)
- [ ] **Leaderboard, stats, achievements**
- [ ] **Random maps** ஒவ்வொரு match-லயும் (G15)
- [ ] **புது stages / புது power-ups**
- [ ] **Voice chat அல்லது quick-phrase buttons** (G3)
- [ ] **Spectator mode, replays**
- [ ] **Practice / solo mode**
- [ ] **Emotes, cosmetics, skins**
- [ ] **Daily challenges, ranked matches**

---

## பகுதி 6: Phase 1-ஐ எப்படி build பண்ணுவது (Milestones)

Phase 1-ல 7 stages இருப்பதால் **ஒரே prompt-ல கட்டக்கூடாது.** கீழ்க்கண்டபடி 5 milestones-ஆ பிரிக்கணும். ஒவ்வொன்னும் முடிஞ்சதும் விளையாடிப் பார்த்து, சோதனை pass ஆனபிறகுதான் அடுத்தது.

| Milestone | என்ன கட்டணும் | சோதனை (4.4 இல்) |
|---|---|---|
| **M1** | Server + Lobby: create, link, join, teams, names, host, Start | 1–4 |
| **M2** | Real-time core: movement, HUD, power-ups, **Stage 1, 2**, reconnect | 5–8, 16 |
| **M3** | **Stage 3, 4**: bridge, lever, plate, map pieces, chat | 9, 10 |
| **M4** | **Stage 5, 6**: maze + vision, floating stones | 11, 12 |
| **M5** | **Stage 7**, treasure, Victory, Back to Lobby, match timer | 13–15, 17 |

### தொடங்கும் முன் எழுத வேண்டிய spec files
1. `doc/GAME_SPEC.md`: பகுதி 4.2 அடிப்படையில் stage விதிகள் + labels அகராதி
2. `doc/constants.json`: பகுதி 4.1 ⑨ எண்கள்
3. `doc/TECH_SPEC.md`: stack, tick rate, events, state machine (Lobby → Stage 1…7 → Victory), reconnect token

---

## பகுதி 7: Phase 1 தொடங்கும் முன் Checklist

(என் default சரின்னா tick பண்ணுங்க. வேற வேணும்னா சொல்லுங்க.)

**பொது**
- [ ] எல்லாமே **top-down**, 4 திசை, தனி jump/climb இல்ல
- [ ] Interact key = `E`, பொருள்கள் auto-pickup
- [ ] Phaser + Node + Socket.IO, server authoritative, 20 ticks/s
- [ ] Hosting = ஒரே long-running Node server. Desktop browser மட்டும்
- [ ] பழைய code மற்றும் design files `archive/`-க்கு
- [ ] Team max = 3, min total = 3 to start, N-formulas (4.1 ⑤)
- [ ] Progress = stage முடிஞ்சா மட்டும்
- [ ] Match limit = 30 நிமிடம். Stage 4-ல `M` மறுபார்வை
- [ ] Layout-ஐ AI வடிவமைக்கும், `levels/*.json`
- [ ] எல்லா எண்களும் `constants.json`-ல
- [ ] Settings pause பண்ணாது. Host = join வரிசையில அடுத்தவர்
- [ ] Placeholder art, audio இல்ல

**Stage முடிவுகள்**
- [ ] Stage 3: lever + plate + தனி lanes, விழுந்தா 3 s respawn, rope Phase 2
- [ ] Stage 4: simple team text chat, `M` மறுபார்வை, 2 fixed maps
- [ ] Stage 5: ஒரே maze, 2 entrances, switch இல்ல, lava இல்ல, team-பகிர்ந்த vision
- [ ] Stage 6: scripted கற்கள் (4 s → crack, 2 s → sink, 10 s → மறுபடி)
- [ ] Stage 7: "4 பாகம் தேடு, வரிசைப்படி பொருத்து", ஒவ்வொரு team-க்கும் தனி படகு, tie = முதல் message
- [ ] 4.4-ல உள்ள 17 acceptance criteria ஏத்துக்கிறோம்

இவற்றை நான் `GAME_SPEC.md`, `constants.json`, `TECH_SPEC.md` ஆக வரைவா எழுதித் தரவா?
