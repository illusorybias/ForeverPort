# Changelog

All notable changes to **ForeverPort** for **World of Warcraft: Forever (`1.60.1` / `Interface 16001`)** are documented here.

## 1.2.0 (2026-12-26 — Out-of-the-Box Cross-Addon Scroll & Portal Network Bridges & Scroll Gameplay Fixes — FU-127, ERR-113)

- **Out-of-the-Box Multi-Network Interoperability & Smart 2-Spare-Slot Channel Budget Guard (`ForeverPortCore.lua`, `ForeverPortUI.lua`, `ForeverPortInns.lua` — `FU-127`):**
  - **Standard Channel Wait & 2-Spare-Slot Budget Guard:** Delays all hidden addon channel joins until `/1 General` (`GetChannelName(1) > 0`) is ready (with bounded `8.0s` cityless/instance fallback), hides every joined bridge channel across all `ChatFrame1..NUM_CHAT_WINDOWS` (`ChatFrame_RemoveChannel`), suppresses `CHAT_MSG_CHANNEL_NOTICE` spam, aborts cleanly on any rogue `CHANNEL_PASSWORD_REQUEST` / `WRONG_PASSWORD` (`OFF_LIMITS_PASSWORD`, zero access-control bypass), never calls `LeaveChannelByName` from async timers (`Interface 16001` `ADDON_ACTION_BLOCKED` guard), and strictly preserves **`>= 2` spare free slots** out of WoW's 10-channel cap!
  - **Official MIT `LibSharedScrollsNetwork-3.0` (`r9`) Two-Way Bridge (`LiminalPassageNet` / `LiminalPassage`, Default ON):**
    - Vendored unmodified MIT `LibStub` + `LibSharedScrollsNetwork-3.0` (`r9`, preserving MIT `LICENSE`) under `Libs/LibSharedScrollsNetwork-3.0/` with `SetSpareSlots(2)` and ownerless `Refresh(false)` session management.
    - **Full Two-Way Traveler & Host Interop:** Maps live `LSSN-3.0` hosts into the Inn Directory (`[Shared Net]` badge) with automatic character-key deduplication (`wireName:lower()`) so dual-addon hosts merge into 1 row keeping `ForeverPort`'s rich rating/pricing metadata (`alsoOnLSSN = true`); syncs `SetOpen` with Inn hosting, wires `SetInviteCheck` through `ForeverPort`'s Ignore / Min-Star / Auto-Accept vs Manual Confirm popup (`FOREVERPORT_EXTERNAL_VISIT`), and wires `Ask` -> `Answered` -> `PARTY_INVITE_REQUEST` auto-accept (with deferred `GROUP_ROSTER_UPDATE` popup hide) -> `Arrived` / `Cancel`!
  - **Zero-Slot `MageLink` (`0` Channels, `WHISPER` Prefix `MageLink`, Default ON):** Answers `P:<classicAreaTableID>` across 47 verified Classic/Forever Inn & Capital `AreaTable` IDs (`S:<resting>:<auto>:<town>`) and routes `R:<classicAreaTableID>` through `ForeverPort`'s invite/confirm gate.
  - **`Portaxi` Two-Way Inn-Hop & City Taxi Bridge (`PortaxiNet` / Prefix `PTX`, Default ON when `>= 2` spare slots remain):** Parses `HOST|1` / `UNHOST|1` Inn hosts (`[Portaxi]` badge) and `HELLO|1` / `BYE|1` city portal sellers, and supports two-way `HOP|1|<reqId>|<mageLevel>` <-> `HOPOK|1|<reqId>` (where Traveler invites Host on `HOPOK`!) / `HOPNO|1|<reqId>|<reason>` handshakes.
  - **`PortalTaxi` Mage Duty Bridge (`PortalTaxi` + `GUILD` / Prefix `PTAXI`, Default ON when `>= 2` spare slots remain):** Parses `DUTY^<1|0>^...` live Mage portal duty beacons (`[PortalTaxi]` badge) and `JOB^` updates.
  - **`Liminal Passage` Clean-Room Query/Whisper Bridge (`LiminalPassage` / Prefix `LIMPASS`, Default ON when `>= 2` spare slots remain):** Clean-room interoperability (`Q~` / `P~` / `R~` / `A~solo|lead|same` / `I~` / `T~`, zero ARR code copied, dead placeholder prefixes removed).
  - **Live Bridge Telemetry & Controls:** Added clean network badges (`[FP]`, `[Shared Net]`, `[Portaxi]`, `[PortalTaxi]`, `[Liminal]`), row source tooltips, live bridge status strip + `Extra Bridges` toggle + `Sync All Bridges` button in `Host & Settings`, and `/fp status` + `/fp bridges [sync|lssn|magelink|portaxi|portaltaxi|limpass|extra]`.
- **Fixed `ERR-113` Forever `1.60.1` Scroll of Liminal Passage (`213548` / `434752`) Cast, Summon & Sleeping Bag Bugs (`ForeverPortCore.lua`, `ForeverPortUI.lua`, `ForeverPortInns.lua`):**
  - **Party-Targeted `Cast Scroll` Macro (`<= 255B`):** Out of combat on `GROUP_ROSTER_UPDATE` / `HOP_UPDATED`, resolves the active hop host's `party1..party4` unit token (with `/targetexact <hostWireName>` fallback) and updates `ForeverPortCastScrollBtn` & `ForeverPortLFGCastScrollBtn` `macrotext` to `/target partyN\n/use [@partyN,exists,nocombat] item:213548` so Scroll `213548` always has the resting party host targeted, plus direct `spellID == 434752` + `C_Spell.GetSpellName` cast detection on `Interface 16001`.
  - **`CONFIRM_SUMMON` Validation & Blank Ghost-Popup Cleanup:** Validates `C_SummonInfo.GetSummonConfirmSummoner()` (secret-value guarded) against your active hop host on `CONFIRM_SUMMON`, optionally auto-confirms your own Scroll summon (`settings.autoConfirmScrollSummon`, default ON), calls `StaticPopup_Hide("CONFIRM_SUMMON")` after `ConfirmSummon()` / `CANCEL_SUMMON` / `LOADING_SCREEN_DISABLED` so blank ghost popups never linger, and records hop arrival cleanly on post-teleport load.
  - **Cozy Sleeping Bag (`1331671` `"Resting"` & `429960`) Outdoor Rejection + `Powderfuse Port` (`2548`):** Rejects outdoor Cozy Sleeping Bag auras (`1331671` `"Resting"` and `429960`) before Pass 3 location fallback outside the 6 Major Capitals (`1453..1458`) — even in single-inn zones like Durotar (`1411`) and Elwynn Forest (`1429`) — while keeping `1229741` (`"Camp Benefits"`) non-blocking inside real Inns and adding neutral `Powderfuse Port` (`mapID = 2548`) & `Summit of Eternity` (`mapID = 2482`) to `STATIC_INNS`.
  - **Pre-Existing Fixes Caught in Audit:** Unified polymorphic `FP:PinLocation` (`4-arg` coordinate pin + `1-arg` Inn/zone pin) and added `FP:GetKnownPortalMask()` (`16001` `C_SpellBook.IsSpellKnown` compatible) for Guide Step 3.

## 1.1.0.01 (2026-12-20 — Hotfix: Eliminate Combat Lockdown Close/Drag Blocks on All ForeverPort Windows — ERR-100)

- **Fixed `ERR-100` (ForeverPort Window Unable to Close or Drag in Combat — `ForeverPortCore.lua`, `ForeverPortUI.lua`):**
  - **Root Cause Eliminated:** Previously, three `SecureActionButtonTemplate` buttons (`ForeverPortCastScrollBtn`, `ForeverPortLFGCastScrollBtn`, `ForeverPortToastTargetBtn`) were parented directly to `ForeverPortMainFrame`, `ForeverPortLFGEmbedPanel` (and thus Blizzard's `LFGParentFrame`), and `ForeverPortArrivalToast`. In WoW's frame engine, parenting a secure button implicitly protects its entire ancestor chain, blocking `Hide()`, `Show()`, `StartMoving()`, Escape (`UISpecialFrames`), `/fp`, and LFG close during combat lockdown.
  - **UIParent State-Driven Secure Overlays:** Replaced all three child secure buttons with plain insecure `UIPanelButtonTemplate` slot buttons (`castScrollSlotBtn`, `castSlotBtn`, `targetSlotBtn`) and moved all three `SecureActionButtonTemplate` buttons onto **`UIParent`** lazily (strictly when `not InCombatLockdown()`), positioned cleanly over their slots via `AnchorOverlayToSlot` (scale-aware `UIParent` coordinates so zero parent OR anchor taint touches any window!) with Blizzard's native `RegisterStateDriver(btn, "visibility", "[combat] hide; show")` hiding them automatically on combat start.
  - **100% Combat-Safe Close, Escape, Slash, LFG & Drag:** Added `COMBAT_STARTED` notification on `PLAYER_REGEN_DISABLED`, wired `FP:SyncSecureActionOverlays()` across window `OnShow`/`OnHide`/`OnDragStart`/`OnDragStop`, `RefreshMainUI`, `RefreshLFGEmbedPanel`, `ShowArrivalToast`, `SCROLL_UPDATED`, `COMBAT_STARTED`, and `COMBAT_ENDED` (lazily materializing deferred overlays and applying pending `/targetexact` macros upon leaving combat), added `ForeverPortArrivalToast` to `UISpecialFrames`, and enabled clicking the LFG side tab in combat to close an open embed panel cleanly.

## 1.1.0 (2026-12-15 — Searchable Opt-In On-Call Inn Runners DB & 5-Step Guide — FU-106)

- **Searchable Opt-In "On-Call Inn Runners" Database (`ForeverPortCore.lua`, `ForeverPortUI.lua`, `ForeverPortInns.lua` — `FU-106`):**
  - **Strict Opt-In Directory (`ForeverPortDB.onCallDB`, default `OFF`, capped at `250` entries with LRU + 7-day stale pruning):** Players who opt in advertise their auto-detected Hearthstone (`GetBindLocation()`), preferred Inn coverage (`All Inns`, `Kalimdor`, `Eastern Kingdoms`, `Capital Cities`, or custom Inns/Zones), short note, default fee/tip (`Free / Tips` or Gold/Silver), and live status (`ONLINE`, auto-`BUSY` in combat/instance/AFK/dead, or `SEEN Xm/Xh AGO`). Opting out immediately broadcasts `OCO` so peers remove you right away.
  - **Dedicated `On-Call Runners` Tab & LFG Embed Quick Button (`/fp oncall`):** Instant search across runner name, zone, Hearthstone, coverage, and note; stackable quick filters (`Online`, `Free/Tip`, `4+ Stars`); clickable `ASC`/`DESC` sortable headers (`Runner`, `Status / Zone`, `Hearth & Inns`, `Fee`, `Rating`); scrollable faction-filtered **Target Inn Picker** dropdown (`ForeverPortInns.lua`); and hardware-click **`Message`** whisper (`60s` per-target anti-spam cooldown, respects local Private Ignore, preserves multi-word WoW: Forever character names).
  - **Runner Incoming Request Toast (`ForeverPortOnCallToast`):** When opted in, incoming `[ForeverPort] On-Call Inn Request:` whispers pop a draggable, dual-theme `HIGH`-strata toast with 3 hardware-click actions: **`On My Way!`** (whispers caller), **`Pin Inn`** (native map waypoint / TomTom bridge), and **`Decline`**.
  - **Upgraded 5-Step Interactive Guide (`ForeverPortWalkthroughFrame` + `FP:ShowGuide(step)`):** Added Step 4 covering On-Call Inn Runners with live opt-in toggle & quick-open button, exposed `ForeverPort:ShowGuide(step)` for `WOWEngine`'s Core Tutorial Hub, and guarded auto-open cleanly when hosted inside `WOWEngine` (`zero` login/hub popup spam!).

## 1.0.4.03 (2026-12-15 — Hotfix: Thunder Bluff & Capital Flight-Path Landing Auto-Resume — ERR-090)

- **Fixed `ERR-090` ForeverPort Not Auto-Resuming Hosting When Landing Off Flight Path in Thunder Bluff (`ForeverPortCore.lua`, `ForeverPortInns.lua`):**
  - **Eliminated `16001` (`12.0` Engine) `PLAYER_CONTROL_GAINED` / `UnitOnTaxi` / `IsResting()` Settle Race:** Added bounded post-landing `C_Timer.After` settle checks (`0.25s`, `0.75s`, `1.5s`, `3.0s`) on `PLAYER_CONTROL_GAINED` & zone/resting transitions PLUS a lightweight `1.5s` `pauseWatchTicker` active ONLY while flight/dead-paused (`0.00 ms` idle CPU when active or stopped!) so landing at Thunder Bluff or any capital/inn flight pad ALWAYS flips cleanly from `PAUSED (On Flight Path)` -> active `HOSTING`, re-enables auto-accept, and broadcasts a fresh host beacon!
  - **Added 3.5s Touchdown Grace & Outdoor-Inn Flight Promotion:** Preserved `FLIGHT_PATH` pause state across the brief post-touchdown `IsResting()` tick (zero flicker to `OUTSIDE_INN`) and promoted hosting auto-stopped on walking out of an outdoor Inn doorway directly to a Flight Master within `90s` (strictly cleared on manual Stop Hosting) so outdoor-inn -> capital flights auto-resume seamlessly too.
  - **Hardened Thunder Bluff & All 6 Capital Flight-Pad Detection + `16001` Secret-Value Guards:** Added `Central Rise`, `Wind Rider Roost`, `High Rise`, `Middle Rise`, `Skyway`, and all 6 capital districts to `STATIC_INNS`, updated `Pass 2` capital matching to resolve by `mapID` (`1456` Thunder Bluff, etc.) even when zone text lags, fixed empty `GetRealZoneText()` fallback to `GetZoneText()`, and wrapped `UnitOnTaxi` / `IsFlying` / `UnitIsDeadOrGhost` / `IsResting` / zone APIs with `issecretvalue` + `pcall` shields.

## 1.0.4.02 (2026-12-14 — P0 Hotfix: Passive Trade Gold Verification & 300s Post-Arrival Window — ERR-081)

- **Fixed `ERR-081` Passive Trade Gold Not Tracked on Either Character (`ForeverPortCore.lua`):**
  - **Eliminated `TRADE_CLOSED` Zero-Wipe Race:** Locked `playerCopper` / `targetCopper` snapshots on `TRADE_ACCEPT_UPDATE(1, 1)` (also supporting boolean `true`) and set `tradeState.closed = true` immediately on `TRADE_CLOSED` so post-close zero resets from `TRADE_MONEY_CHANGED` / `TRADE_ACCEPT_UPDATE(0, 0)` can NEVER wipe captured copper before `UI_INFO_MESSAGE(errType, "Trade complete.")` arrives!
  - **Expanded Trade Event & Name Coverage:** Registered `TRADE_PLAYER_ITEM_CHANGED` and `TRADE_TARGET_ITEM_CHANGED`, resolved full space-separated partner names via `UnitFullName("NPC")` / `UnitName("NPC")` / `TradeFrameRecipientNameText` / `target` (preserving spaces like `"Blood Countess"`), checked BOTH `arg2` and `arg1` on `UI_INFO_MESSAGE`, and added a `0.35s` `TRADE_CLOSED` fallback commit (with `committed` + `seq` guards preventing double-counting).
  - **300-Second `recentInteractions` Window + Manual-Accept Host Recovery + Live Directory Match:** Matches trades within 5 minutes of arrival/completion (even after leaving party or when Host accepted manually with Auto-Accept OFF!), updates BOTH `goldSpentCopper`/`paidRides` (or `goldEarnedCopper`/`paidHostedRides`) AND BOTH `topSpenders` & `topEarners` leaderboards, and prints verified chat confirmation immediately.
  - **Protected Paid/Tip Rides From Premature Auto-Leave:** Tightened `autoThankLeave` strictly to `FREE` / `AFK-FREE` rides so `TIP` and `FIXED` rides never auto-leave before payment trades complete.

## 1.0.4.01 (2026-12-14 — Hotfix: Fix Host Beacon Pill 3rd-Line Wrap Overflow — ERR-077)

- **Fixed `ERR-077` Host Beacon Pill Text Wrap Overflow (`ForeverPortCore.lua`, `ForeverPortUI.lua`):**
  - Locked both `line1` and `line2` of `ForeverPortHostBeaconPill` to strict single-line rendering (`SetWordWrap(false)`, `SetMaxLines(1)`, `SetNonSpaceWrap(false)`, pcall-safe) and expanded pill height to `42px` so text can NEVER wrap onto a 3rd line or clip the bottom gold border.
  - Shortened transit/paused sublines (`Auto-resumes when landed in an Inn`, `Auto-resumes when alive in an Inn`, `Step into an Official Inn to resume`) and added explicit `PAUSED_FLYING` / `PAUSED_DEAD` beacon states.
  - Added dynamic auto-fit pill width (`264px`..`360px` via `GetUnboundedStringWidth` / `GetStringWidth` + `48px` padding) so every state — including long Inn names like `Rog'mar (The Riverglades)`, `HOSTING (AFK - FREE)`, and `PAUSED (On Flight Path)` — fits cleanly with balanced left/right padding.

## 1.0.4 (2026-12-14 — 4-Step First-Time Host & Portal Seller Walkthrough)

- **Interactive 4-Step First-Time Host & Portal Seller Walkthrough (`ForeverPortCore.lua`, `ForeverPortUI.lua`):**
  - Added SavedVariables flag `settings.walkthroughSeen = false` so first-time users are automatically greeted by the non-blocking, draggable **`ForeverPortWalkthroughFrame`** (`HIGH` strata, `SetToplevel(true)`, `0` `DIALOG` conflicts, `0` non-ASCII tofu boxes) on their first open of `ForeverPort` or the `Looking For Group` embed (never in combat or while dead).
  - **Step 1 — Welcome & Pick Your Role:** Overview of Traveler, Inn Host (`Friend of Mage` any class / `Arcane Host` Mage), and Mage Portal Seller modes with live interactive role quick-pick buttons (`Set: Friend of Mage (Any)` / `Set: Arcane Host (Mage)`).
  - **Step 2 — How to Host an Official Inn (3 Easy Steps):** Grounded/resting Inn entry (flight-path auto-pause), rate selection (with AFK = FREE Goodwill notice), and `Start Inn Hosting` / Beacon Pill overview with live current-Inn readiness readout.
  - **Step 3 — How to Sell Mage City Portals (3 Easy Steps):** Live detected Capital Portals & `Rune of Portals` (`itemID 17032`) bag count readout, rate/auto-accept setup, and `Sell City Portals` + `Looking For Group` buyer flow.
  - **Step 4 — Safety, AFK Stats & Ready to Roll:** 6-Gate Auto-Accept, Min Traveler Rating, Local Private Ignore, AFK Goodwill Ranks & Top-100 Graphs, core slash commands, plus 1-click **`Open Host & Settings`**, context-aware **`Start Hosting Now`** (auto-enabled when grounded in an Official Inn), and **`Finish`** action buttons.
  - Added **`? Guide`** button in the primary tab row, **`How to Host / Sell Guide`** button in `Host & Settings`, **`/fp guide`** / **`/fp walkthrough`** slash commands, and `ForeverPort Host Guide` in `IllusoryBiasHub` quick menu.
  - Verified **`overlaps=0, overflows=0` (`TOTAL_ERRORS=0`)** across all 7 panels (`main`, `host`, `net`, `hostPrompt`, `walkthrough`, `stats`, `lfg`) via automated 2D bounding-box audit.

## 1.0.3 (2026-12-14 — Toggleable Inn / Capital Host Prompt Toast)

- **Toggleable Inn / Capital Host Prompt Toast (`ForeverPortCore.lua`, `ForeverPortUI.lua`):**
  - Added default-ON SavedVariables setting `settings.promptHostOnInnEnter = true`, **`Prompt to Host on Inn / Capital Entry`** checkbox in `Host & Settings`, and **`/fp prompt`** slash command to toggle ON/OFF anytime.
  - Entering an Official Inn or Capital City while grounded, resting (`IsResting()`), out of combat, and not hosting pops a themed, draggable `ForeverPortHostPromptToast` (`HIGH` strata, `SetToplevel(true)`) with **3 crisp actions**: **`Host Now`** (opens Inn hosting immediately), **`Not Now`** (15m per-inn debounce, resets immediately at a different Inn/Capital), and **`Turn Off`** (disables prompt cleanly).
  - Strictly respects `IsBlockedInTransit()` (never prompts on flight paths, flying, or dead) and auto-hides immediately upon leaving the Inn/Capital, starting hosting, boarding a flight path, or dying.
  - Expanded `ForeverPortMainFrame` (`548px` -> `574px`, `hostPanel` `648x418`) and verified **`overlaps=0, overflows=0`** via automated 2D bounding-box audit across all panels.

## 1.0.2.03 (2026-12-14 — Emergency Hotfix: Preserve Full Space-Separated wireName on Whisper/Invite — ERR-073)

- **Fixed `ERR-073` (`No player named '<FirstWord>' is currently playing.` on Two-Word WoW: Forever Character Names in `ForeverPortCore.lua`):**
  - Fixed `ParseNameParts()` / `NormalizeName()` to strip ONLY `-Realm` while preserving full space-separated character names (`"Blood Moon-Forever"` -> `wireName = "Blood Moon"`, NEVER `"Blood"`!) across `SendChatMessage`, `SendAddonMessage`, `InviteUnit`, `/targetexact`, `RequestPort`, `RequestPortal`, handshakes, trades, and ratings.
  - Keyed remote directory entries by `wireName:lower()` so two distinct players sharing a first word (e.g., `"Blood Fang"` vs. `"Blood Moon"`) NEVER overwrite each other, while adding a compact `UnitGUID("player")` tag (`H|` field `16`, `P|` field `15`) for collision-free self-echo deduplication.
  - Strictly separated visual display (`GetDisplayName(entry)`) from routing (`entry.wireName`).

## 1.0.2.02 (2026-12-14 — Hotfix: Pause Hosting on Flight Paths ERR-072 & Native Blizzard LFG Side Tabs)

- **Fixed `ERR-072` Flight-Path Hosting Pause (`ForeverPortCore.lua`, `ForeverPortUI.lua`):**
  - Added strict `IsBlockedInTransit()` guard checking `UnitOnTaxi("player")`, `IsFlying()`, and `UnitIsDeadOrGhost("player")`, wired directly to `PLAYER_CONTROL_LOST` and `PLAYER_CONTROL_GAINED` alongside `PLAYER_UPDATE_RESTING` / `ZONE_CHANGED*`.
  - Boarding a flight path immediately pauses Hosting (`hostingPaused = true`, broadcasts offline `O|`, disables Auto-Accept, and updates the On-Screen Host Beacon Pill to amber **`PAUSED (On Flight Path)`**). Flying over an Official Inn can NEVER trigger Hosting; auto-resume requires being grounded (`not UnitOnTaxi`) AND actively resting (`IsResting()`) inside an Official Inn!
- **Native Blizzard LFG Side Tab Geometry, Beveled Art & Seamless Switching (`ForeverPortUI.lua`):**
  - Upgraded `_G.IllusoryBiasLFGSideTabs` (`rev = 2`) to dynamically measure Blizzard's real right-edge LFG side tabs (`width`, `height`, and exact vertical gap, fallback `46x48`, `5px` gap) and render matching dark beveled frames, scaled `0.72x` cropped icons, `ButtonHilight-Square` hover highlights, bright golden-yellow active border/glow, and zero-taint `HookScript("OnClick")` seamless switching across all native LFG tabs!

## 1.0.2.01 (2026-12-14 — Hotfix: Fix ERR-071 Host & Settings Layout Collision)

- **Fixed `ERR-071` Widget Overlap in `Host & Settings` (`ForeverPortUI.lua`):**
  - Expanded `ForeverPortMainFrame` height (`498px` -> `548px`, `hostPanel` `648x392`) and anchored the Local Private Ignore controls (`EditBox`, `Add Ignore`, `Remove`, `ignoreStatus`) cleanly below `Min Traveler Rating` & `Theme` via strict `TOPLEFT` layout coordinates.
  - Verified mathematically via automated 2D bounding-box audit across `mainFrame`, `netPanel`, `hostPanel`, and `statsFrame`: **`0` overlapping widgets** and **`0` panel overflows** (`>= 8px` vertical / `>= 10px` horizontal clearances).

## 1.0.2 (2026-12-14 — AFK-Free Hosting, AFK Tracking & Wild Goodwill Analytics)

- **Default "AFK While Hosting = FREE Ports" Notice & Live AFK Mode (`ForeverPortCore.lua`, `ForeverPortUI.lua`):**
  - Added default-ON `settings.afkFreePorts = true` with a visible notice banner across BOTH `Live Mage Network` and `Host & Settings` (plus LFG Side Tab tooltip and `Host & Settings` checkbox / `/fp afkfree`): *"Notice: While AFK & Hosting in an Official Inn, all ports are automatically FREE and tracked in AFK Stats!"*
  - Live `PLAYER_FLAGS_CHANGED` + `pcall(UnitIsAFK, "player")` detection automatically starts an AFK Hosting Session while hosting in an Official Inn, broadcasts your beacon as **`FREE (AFK)`** (`[AFK-FREE]` badge matched by the `Free` filter!) WITHOUT overwriting your normal saved fee/tip, updates the On-Screen Host Beacon Pill to **`HOSTING (AFK - FREE)`** with live AFK Hop counter, and auto-whispers incoming riders that the host is AFK and the port is FREE so riders auto-thank/leave cleanly.
  - Returning from `<AFK>` (or stopping hosting / leaving the Inn) immediately restores your normal listed fee/tip, finalizes session stats, prints a crisp **Welcome Back! AFK Hosting Summary** in chat, and pops a dismissible **`ForeverPortAfkSummaryToast`** (`HIGH` strata, `SetToplevel(true)`, auto-hides on death) with **View AFK Stats** & **Dismiss**.
- **Wild Bounded AFK & Goodwill Analytics (`ForeverPortCore.lua`, `ForeverPortStatsUI.lua`, hard cap `<= 55 KB`):**
  - Tracks Lifetime AFK Ports Hosted, AFK Hours/Minutes, AFK Ports/Hr, Estimated Goodwill Gifted (normal listed rate or `20s` goodwill benchmark), Personal Best AFK Streak, Longest AFK Session, Active/Total AFK Sessions, Last AFK Session Recap, Rider AFK-Free Ports Taken & Gold Saved, plus bounded Inn (`<= 100`), 24-Hour (`0..23`), Class, Race, and 25-entry Recent AFK Rider ring buffer telemetry.
  - Added 7 unlockable **AFK Goodwill Ranks**: `Novice Doorman` (`0`), `Sleepy Gatekeeper` (`1+`), `Innkeeper's Ghost` (`10+`), `Arcane Nightwatch` (`25+`), `AFK Archmage` (`50+`), `Eternal Leyline Saint` (`100+`), and `Immortal Portal Deity` (`250+`).
  - Added **`AFK Heroes`** Top-100 leaderboard tab (`db.leaderboards.topAfkHeroes`, synced across peer beacons + self), upgraded **`Overview`** with the live AFK Goodwill Telemetry readout, added **`/fp afkstats`**, and added 4 new zero-alloc pure-Lua Bar Graph modes (**`AFK 24h`** chronological 2-hour buckets, **`AFK Inns`**, **`AFK vs Live`**, and class-colored **`AFK Class`**).

## 1.0.1.02 (2026-12-14 — Hotfix: Clickable Sortable Headers & Single/Full Name Dedupe — ERR-070)

- **Clickable Sortable Column Headers (`ForeverPortUI.lua`):**
  - Made every column header (`Destination Inn`, `Host`, `Role`, `Listed Rate`, `Rating`) clickable in the Full Window with crisp ASCII sort arrows (`[^]` / `[v]`, zero Unicode tofu boxes) toggling ASC ↔ DESC and persisted across live refreshes (`sortKey`, `sortAsc`).
  - Added a synced clickable Sort Bar (`Inn` | `Host` | `Role` | `Fee` | `Rate`) right inside the native Looking For Group embedded panel (`ForeverPortLFGEmbedPanel`).
- **Single vs. Full/2nd Name Deduplication & User Preference (`ERR-070` in `ForeverPortCore.lua` & `ForeverPortUI.lua`):**
  - Normalized every live host key strictly to its single lowercase `baseName` while tracking `baseName`, `secondName`, `fullName`, and `wireName` internally — purging/merging any duplicate entries and capturing self echoes without ever creating a second row or showing `Request`/`Port` next to yourself.
  - Added user preference **`Show Full / 2nd Name`** (`settings.showSecondName`, default `false` — single name only!) in `Host & Settings` + `/fp fullname` slash command; second/full names are only displayed when allowed by user preference.

## 1.0.1.01 (2026-12-14 — Hotfix: Fix ERR-067 Star Tofu Boxes, Checkbox Overlap, Realm Self-Echo & LFG Tab Order)

- **Zero Tofu Boxes (`ForeverPortCore.lua`, `ForeverPortUI.lua`, `ForeverPortStatsUI.lua`):** Replaced all literal Unicode star/check/dash glyphs (`★`, `✓`, `—`, `•`) with WoW's crisp built-in gold star texture (`|TInterface\TargetingFrame\UI-RaidTargetingIcon_1:11:11|t`) and universal ASCII labels (`4+ Stars`, `0 Stars`, `Top Rated`, `OK`).
- **Fixed `Host & Settings` Checkbox Overlap (`ForeverPortUI.lua`):** Shortened left-column labels (`LibSharedScrollsNetwork-3.0 Interop` with full tooltip, `Auto-Thank & Leave on Free Rides`, `Group Finder Side Tab & Embed`) and shifted the right column to `x = 360` for generous `>= 60 px` clearance.
- **Fixed Duplicate Self-Entry With Realm Suffix (`ForeverPortCore.lua`):** Upgraded `NormalizeName()` to strip realm suffixes separated by either `-` or whitespace (`Illusorybias-Lockherbmine` / `Illusorybias Lockherbmine`) and added case-insensitive `IsSelfName()` deduplication so your own P2P echoes are never listed twice.
- **Zero-Race Ordered LFG Side Tab Stacking (`ForeverPortUI.lua`):** Introduced shared `_G.IllusoryBiasLFGSideTabs` + `_G.IllusoryBiasLayoutLFGSideTabs()` (`ForeverPort` `order = 1`, `ForeverBarker` `order = 2`) so both side tabs stack cleanly below Blizzard's bottom-most native LFG tab regardless of alphabetical addon load order!

## 1.0.1 (2026-12-14 — Classic Mage Portal Sellers Mode, Waypoint Pinning & Top Portal Stats)

- **Classic Mage `Portal Sellers` Mode (`ForeverPortCore.lua`, `ForeverPortUI.lua`):**
  - Auto-detects all 6 verified WoW: Forever `1.60.1` Mage Group Portals via `IsSpellKnown`: Alliance (`Stormwind` `10059`, `Ironforge` `11416`, `Darnassus` `11419`) & Horde (`Orgrimmar` `11417`, `Undercity` `11418`, `Thunder Bluff` `11420`), plus live O(1) `Rune of Portals` (`17032`) bag count.
  - Added `Sell City Portals` toggle (`/fp portal` or Host & Settings button) broadcasting city/subzone, `(mapID, x, y)`, known portal cities, runes, and in-game gold/silver rate on the hidden P2P channel.
  - Added `All` | `Inns` | `Portals` | `Free` | `Friend` | `4★+` filters in both the Full Window and Native LFG Embed (`ForeverPortLFGEmbedPanel`), 1-click `Pin` (TomTom + native `C_Map.SetUserWaypoint`), 1-click `Request Portal` (`QP|` nonce whisper + `InviteUnit` + Seller 6-gate Auto-Accept), passive trade gold verification, and mutual-nonce `1–5 ★` ratings.
  - Updated On-Screen Host Beacon Pill to clearly display `INN + PORTALS` or `PORTAL SELLER • <Zone> • <Rate>` when selling portals, and added mutual-yield coordination with `ForeverBarker` inside `Looking For Group`.
- **Top Portal Sellers & Portal Cities Visual Graphs (`ForeverPortStatsUI.lua`):**
  - Added `Top Portal Sellers` sub-tab under `Top Hosts` and `Portal Cities` pure-Lua bar graph under `Bar Graphs`.

## 1.0.0.01 (2026-12-14 — Hotfix: Fix ERR-066 Quick Menu Recursion, Native LFG Embed & Host Beacon Pill)

- **Fixed `[WOWEngine] Quick Menu error: error in error handling` (`ERR-066` in `ForeverPortCore.lua`):**
  - Eliminated mutual infinite recursion between `FP:UpdateCurrentInn()` (`L664`) and `FP:StartHosting()` (`L717`) when `autoHostInInn` was enabled inside an official Inn by adding hard `_updatingInn` / `_startingHost` / `skipAutoHost` guards and a bounded `_notifyDepth` guard on `FP:NotifyUI()`.
- **Zero-Overlap LFG Side Tab & Direct In-Frame Native `Looking For Group` Embed (`ForeverPortUI.lua`):**
  - Replaced the hardcoded `y = -118` tab anchor (which overlapped Blizzard's right-edge LFG side tabs) with dynamic bottom-most tab detection (`PositionLFGSideTab` anchoring strictly below `_G.LFGParentFrameTab2` / right-edge children, fallback `y = -162`, plus post-layout `OnShow` re-anchor).
  - Clicking the `ForeverPort` side tab now opens a sleek, zero-taint native `ForeverPortLFGEmbedPanel` directly inside `LFGListingFrame.Inset` / `LFGBrowseFrame.Inset` (with 7 compact 2-line host cards, Search, Filters, `Host Inn`, `Top-100`, `Full Window`, and 1-click hardware `Cast Scroll`) that automatically hides when any other Blizzard LFG tab is clicked or `LFGParentFrame` closes.
- **Draggable On-Screen Live Host Status Beacon Pill (`ForeverPortUI.lua` & `ForeverPortCore.lua`):**
  - Added a compact, Dual-Themed, `HIGH`-strata draggable Host Beacon Pill (`ForeverPortHostBeaconPill`, position saved in `ForeverPortDB.settings.beaconPos`, `0.00 ms` idle CPU) displaying live Green/Cyan `HOSTING • <Inn> • <Rate>` + `<Role> • Hops • ★` or Amber `PAUSED (Outside Inn)`. Left-Click opens ForeverPort, Right-Click turns Hosting OFF, plus Settings checkbox and `/fp beacon` toggle.

## 1.0.0 (2026-12-14)

- **Initial Full Release (`Interface 16001`):**
  - Added `ForeverPortInns.lua` with ~60 verified WoW: Forever official Inns & Capitals across Eastern Kingdoms, Kalimdor, Zephras Isle (`uiMapID 2521`), The Riverglades (`uiMapID 2548`), and Mount Hyjal, plus dynamic official rest-hub discovery strictly excluding open-world Campfire / Tent / Cozy Sleeping Bag buffs.
  - Added `ForeverPortCore.lua` featuring `Arcane Host` (Mage) & `Friend of Mage` (any class) roles, `Free` / `Suggested Tip` / `Listed Fee` in-game gold pricing, hidden faction-scoped P2P channel (`ForeverPortH` / `ForeverPortA`), optional read-only `LibSharedScrollsNetwork-3.0` passive interop, 6-gate Inn-only `AcceptGroup()` with `15s` verified `"WHISPER"` nonce handshake & instant auto-OFF on leaving the Inn, `Scroll of Liminal Passage` (`213548`) O(1) bag tracking & arrival detection, passive trade gold verification, strict mutual-nonce Two-Way Uber `1–5 ★` ratings, and a `~45 KB` bounded Top-100 SavedVariables engine.
  - Added `ForeverPortUI.lua` with lazy-init Live Mage Network Browser, Host & Settings panel, Arrival & Rating Toast (`SecureActionButtonTemplate` Target Host & Cast Scroll buttons), zero-taint `Blizzard_GroupFinder_VanillaStyle` side tab, Dual Theme (IllusoryBias Navy & Gold / Standard WoW), `/fp` & `/foreverport` commands, and 3-tier `IllusoryBiasHub.lua` (`hub.rev = 1`) + `_G.WOWEngineModules["ForeverPort"]` registration.
  - Added `ForeverPortStatsUI.lua` with lazy-init, zero-alloc pooled `20`-row Top-100 leaderboards (Overview, Top Hosts, Top Travelers, Top Rated ★, Top Earners / Spenders) and pooled `12`-bar pure-Lua horizontal bar graphs (By Class, By Race, Top Destinations).
  - Bundled `Media/ForeverPort-Icon.tga` (`128x128` uncompressed 32-bit RGBA) and verified GitHub Actions CurseForge packaging workflow for WoW: Forever `1.60.1`.
