# Changelog

All notable changes to **ForeverPort** for **World of Warcraft: Forever (`1.60.1` / `Interface 16001`)** are documented here.

## 1.0.0 (2026-12-14)

- **Initial Full Release (`Interface 16001`):**
  - Added `ForeverPortInns.lua` with ~60 verified WoW: Forever official Inns & Capitals across Eastern Kingdoms, Kalimdor, Zephras Isle (`uiMapID 2521`), The Riverglades (`uiMapID 2548`), and Mount Hyjal, plus dynamic official rest-hub discovery strictly excluding open-world Campfire / Tent / Cozy Sleeping Bag buffs.
  - Added `ForeverPortCore.lua` featuring `Arcane Host` (Mage) & `Friend of Mage` (any class) roles, `Free` / `Suggested Tip` / `Listed Fee` in-game gold pricing, hidden faction-scoped P2P channel (`ForeverPortH` / `ForeverPortA`), optional read-only `LibSharedScrollsNetwork-3.0` passive interop, 6-gate Inn-only `AcceptGroup()` with `15s` verified `"WHISPER"` nonce handshake & instant auto-OFF on leaving the Inn, `Scroll of Liminal Passage` (`213548`) O(1) bag tracking & arrival detection, passive trade gold verification, strict mutual-nonce Two-Way Uber `1–5 ★` ratings, and a `~45 KB` bounded Top-100 SavedVariables engine.
  - Added `ForeverPortUI.lua` with lazy-init Live Mage Network Browser, Host & Settings panel, Arrival & Rating Toast (`SecureActionButtonTemplate` Target Host & Cast Scroll buttons), zero-taint `Blizzard_GroupFinder_VanillaStyle` side tab, Dual Theme (IllusoryBias Navy & Gold / Standard WoW), `/fp` & `/foreverport` commands, and 3-tier `IllusoryBiasHub.lua` (`hub.rev = 1`) + `_G.WOWEngineModules["ForeverPort"]` registration.
  - Added `ForeverPortStatsUI.lua` with lazy-init, zero-alloc pooled `20`-row Top-100 leaderboards (Overview, Top Hosts, Top Travelers, Top Rated ★, Top Earners / Spenders) and pooled `12`-bar pure-Lua horizontal bar graphs (By Class, By Race, Top Destinations).
  - Bundled `Media/ForeverPort-Icon.tga` (`128x128` uncompressed 32-bit RGBA) and verified GitHub Actions CurseForge packaging workflow for WoW: Forever `1.60.1`.
