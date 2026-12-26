# ForeverPort — Arcane Inn Network (WoW: Forever 1.60.1)

[![CurseForge](https://img.shields.io/badge/CurseForge-1874018-f16436?logo=curseforge)](https://www.curseforge.com/wow/addons/foreverport) [![WoW: Forever](https://img.shields.io/badge/WoW%3A%20Forever-1.60.1%20(16001)-00aeff)](https://www.curseforge.com/wow/addons/foreverport) [![License: MIT](https://img.shields.io/badge/License-MIT-f5a623)](LICENSE)

**ForeverPort** is a 100% free, MIT-licensed, Blizzard TOS-compliant Arcane Inn Network built exclusively for **World of Warcraft: Forever (`1.60.1` / `Interface 16001`)** by **IllusoryBias**.

- **CurseForge:** [ForeverPort on CurseForge (`1874018`)](https://www.curseforge.com/wow/addons/foreverport)
- **GitHub:** [illusorybias/ForeverPort](https://github.com/illusorybias/ForeverPort)

Connect **Arcane Hosts (Mages)** and **Friends of Mage (any class!)** resting inside ~60 official Azeroth Inns & Major Capitals with travelers holding a **Scroll of Liminal Passage** (`itemID: 213548`) — featuring two-way Uber `1–5 ★` ratings, passive trade gold verification, bounded Top-100 leaderboards, pure-Lua bar graphs, and zero-conflict `WOWEngine` Suite integration.

## Key Features

- **Out-of-the-Box Multi-Network Scroll & Portal Bridges (v1.2.0):** Automatically bridges `ForeverPort` (`ForeverPortH` / `ForeverPortA`), official MIT **`LibSharedScrollsNetwork-3.0`** (`LiminalPassageNet` / `LiminalPassage`, full two-way Traveler & Host interop + automatic host row deduplication), zero-slot **`MageLink`** (`WHISPER`), **`Portaxi`** (`PortaxiNet` / `PTX` two-way Inn-Hop & City Taxi), **`PortalTaxi`** (`PortalTaxi` / `PTAXI` Mage duty), and **`Liminal Passage`** (`LIMPASS`) — waiting for `/1 General`, hiding all background channels from chat tabs, aborting on any password-locked channel, and always preserving **`>= 2` spare free channel slots** out of WoW's 10-channel cap!
- **~62 Verified WoW: Forever Inns & Capitals:** Eastern Kingdoms, Kalimdor, **Zephras Isle** (`Shen'dar Village` & `Valanaar`), **The Riverglades** (`Farholde Keep`, `Rog'mar` & neutral `Powderfuse Port`), and **Mount Hyjal** (`Malorne's Retreat` & `Summit of Eternity`) — plus strict Cozy Sleeping Bag (`1331671` `"Resting"` & `429960`) outdoor rejection while keeping `1229741` (`"Camp Benefits"`) non-blocking inside real Inns.
- **Classic Mage `Portal Sellers` Mode (v1.0.1):** Auto-detects all 6 verified WoW: Forever `1.60.1` capital Mage Portals (`Stormwind` `10059`, `Ironforge` `11416`, `Darnassus` `11419`, `Orgrimmar` `11417`, `Undercity` `11418`, `Thunder Bluff` `11420`) and live `Rune of Portals` (`17032`) count! Mages can sell city portals with map-pinning (`Pin` via TomTom & native User Waypoint), 1-click `Request Portal`, 6-gate auto-accept, trade gold verification, two-way `1–5 ★` ratings, and `Top Portal Sellers` + `Portal Cities` graphs!
- **Arcane Host & Friend of Mage Roles:** Host as a Mage (`Arcane Host`) or any other class (`Friend of Mage`) with transparent in-game rates: **Free**, **Suggested Tip**, or **Listed Fee** (strictly in-game gold/silver only).
- **6-Gate Official-Inn Auto-Accept:** Optional opt-in `AcceptGroup()` strictly gated on standing in an official Inn/Capital, out of combat/instance/group/LFG, a `15s` verified `"WHISPER"` addon nonce handshake, Uber minimum-star filtering, and strictly local Private Ignore (never broadcast). Auto-turns **OFF** the instant you leave the Inn.
- **1-Click `@partyN` Traveler Flow, `CONFIRM_SUMMON` Cleanup & Combat-Safe Windows (v1.2.0):** Search & filter live hosts (`All` | `Inns` | `Portals` | `Free` | `Friend` | `4+ Stars`) across all bridged networks (`[FP]`, `[Shared Net]`, `[Portaxi]`, `[PortalTaxi]`, `[Liminal]`), click **Request Port**, then click the hardware-safe **Cast Scroll** button (`/target partyN` + `/use [@partyN,exists,nocombat] item:213548`) with validated `CONFIRM_SUMMON` handling and zero blank ghost popups. All secure action overlays live on `UIParent` with native `[combat] hide; show` state drivers so every ForeverPort window closes (`X`, `Escape`, `/fp`, LFG tab) and drags freely even in combat!
- **Two-Way Uber `1–5 ★` Ratings & Trade Gold Verification:** Mutual-nonce-bound ratings prevent spoofing; completing an in-game trade automatically highlights **`5 ★ (Trade Verified ✓)`**.
- **5-Step Interactive Host, Portal & On-Call Guide (v1.1.0):** Guides users through picking a role (`Friend of Mage` any class vs `Arcane Host` Mage), hosting Official Inns, selling Capital Portals (`Rune of Portals` `17032`), using the **On-Call Inn Runners** searchable database, and safety/AFK stats — re-open anytime via **`? Guide`** or `/fp guide`!
- **Searchable Opt-In "On-Call Inn Runners" Database (v1.1.0):** Strictly opt-in (default `OFF`, capped at `250` runners with 7-day pruning) directory where players list their Hearthstone, coverage area, custom Inns, note, and fee/tip. Travelers search by Inn/zone/Hearth, pick any Target Inn, and click **`Message`** (`60s` anti-spam cooldown) to whisper a runner — triggering a clean **`On My Way!` | `Pin Inn` | `Decline`** runner toast!
- **Toggleable Inn / Capital Host Prompt Toast (v1.0.3):** Entering any Official Inn or Capital City while grounded and not hosting pops a clean, zero-spam prompt (**Host Now** | **Not Now** [15m per-inn debounce] | **Turn Off**), strictly gated against flight paths and toggleable anytime in `Host & Settings` or via `/fp prompt`!
- **AFK-Free Hosting, Live AFK Tracking & Wild Goodwill Stats (v1.0.2):** Default-ON policy notice across the Full Window, Host Settings & LFG Embed: *"While AFK & Hosting in an Official Inn, all ports are automatically FREE and tracked in AFK Stats!"* Going `<AFK>` while hosting automatically switches your live beacon to **`FREE (AFK)`** (preserving your normal rate for when you return!), auto-whispers incoming riders, updates the Host Beacon Pill to `HOSTING (AFK - FREE)`, and pops a **Welcome Back! AFK Hosting Summary** toast upon returning. Includes 7 unlockable **AFK Goodwill Ranks** (`Novice Doorman` -> `Immortal Portal Deity`), **`AFK Heroes`** Top-100 leaderboard, Goodwill Gifted, Ports/Hr, Personal Record Streaks, 25-rider ring buffer, and 4 new zero-alloc pure-Lua bar graphs (**AFK 24h**, **AFK Inns**, **AFK vs Live**, **AFK Class**) — all strictly capped `<= 55 KB`!
- **Bounded Top-100 & Pure-Lua Graphs (`<= 55 KB` Hard Cap):** Lazy-initialized pooled `20`-row leaderboards (**Overview**, **Top 100 Hosts**, **Top 100 Travelers**, **AFK Heroes**, **Top Rated ★**, **Top Earners / Spenders**) and `12`-bar pure-Lua horizontal graphs (**By Class**, **By Race**, **Top Inns**, **Portals**, **AFK 24h**, **AFK Inns**, **AFK vs Live**, **AFK Class**) with `0.00 ms` idle CPU.
- **Zero-Taint Group Finder Native Embed & Side Tab:** Anchors cleanly below Blizzard's bottom-most `Looking For Group` side tab (zero overlap) and embeds a compact live Arcane Inn Network directly inside `LFGParentFrame`!
- **Draggable Auto-Sizing On-Screen Host Beacon Pill & Flight-Path Auto-Resume (v1.0.4.03):** Single-line locked, dynamically auto-fitted (`264–360px`) live pill displaying Green/Cyan `HOSTING | <Inn> | <Rate>` or Amber `PAUSED (On Flight Path / Outside Inn)` status cleanly inside its gold border, with bounded post-landing settle checks & pause watchdog so landing off any flight path into Thunder Bluff or any capital/inn auto-resumes hosting automatically (Left-Click opens UI, Right-Click stops hosting, position persisted in `ForeverPortDB`).
- **Zero-Conflict `IllusoryBiasHub` & `WOWEngine` Integration:** Works 100% standalone with its own round minimap icon, combines automatically when installed alongside `Snuggies` or `ForeverWaves`, and absorbs seamlessly into `WOWEngine` (`_G.WOWEngineModules["ForeverPort"]`).

## Slash Commands

- `/fp` or `/foreverport` — Toggle the Live Arcane Inn Network browser
- `/fp status` — Print live multi-network bridge & channel-budget telemetry
- `/fp bridges [sync|lssn|magelink|portaxi|portaltaxi|limpass|extra]` — Inspect, sync, or toggle cross-addon network bridges
- `/fp oncall` — Open the Searchable Opt-In On-Call Inn Runners tab
- `/fp guide` or `/fp walkthrough` — Open the 5-Step Interactive Guide
- `/fp stats` — Open Top-100 Leaderboards & Pure-Lua Bar Graphs
- `/fp afkstats` — Open AFK Heroes Top-100 Leaderboard & AFK Goodwill Telemetry
- `/fp host` — Toggle Hosting in your current official Inn
- `/fp portal` — Toggle selling Capital Mage Portals
- `/fp prompt` — Toggle the Inn / Capital entry Host Prompt toast (default ON)
- `/fp afkfree` — Toggle AFK While Hosting = Free Ports (default ON)
- `/fp free` — Switch your listed host rate to Free
- `/fp beacon` — Toggle the On-Screen Host Status Beacon Pill
- `/fp fullname` — Toggle showing Full / 2nd Name (default OFF: single name only)
- `/fp separate` — Toggle keeping a separate standalone minimap icon
- `/fp theme` — Toggle between IllusoryBias Navy & Gold and Standard WoW theme
- `/fp help` — Print command list

## License

MIT License — see [LICENSE](LICENSE).
