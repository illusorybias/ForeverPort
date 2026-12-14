# Changelog

All notable changes to **ForeverPort** for **World of Warcraft: Forever (`1.60.1` / `Interface 16001`)** are documented here.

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
