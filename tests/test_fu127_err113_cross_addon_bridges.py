#!/usr/bin/env python3
"""
ForeverPort v1.2.0 (FU-127 + ERR-113) Comprehensive Cross-Addon Scroll/Portal Bridge,
Channel Budget Guard, Scroll Cast/Summon, Cozy Sleeping Bag Rejection & 2D Layout Suite.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path
from lupa import LuaRuntime

REPO_ROOT = Path(__file__).resolve().parents[1]
WOWENGINE_ROOT = REPO_ROOT.parent / "WOWEngine"

sys.path.insert(0, str(WOWENGINE_ROOT / "agent"))
import lua_validator  # noqa: E402

PASS_COUNT = 0


def check(cond: bool, msg: str) -> None:
    global PASS_COUNT
    if not cond:
        raise AssertionError(f"ASSERTION FAILED: {msg}")
    PASS_COUNT += 1


def strip_wow_colors(s: str) -> str:
    s = re.sub(r"\|T[^|]*\|t", "*", s or "")
    return re.sub(r"\|c[0-9a-fA-F]{8}|\|r", "", s)


# ============================================================================
# 1. Static Validator, TOC Sync (1.2.0), Vendored MIT License & ARR Guardrails
# ============================================================================
errs = lua_validator.validate_repo(REPO_ROOT)
check(len(errs) == 0, f"lua_validator failed on ForeverPort: {errs}")

toc_txt = (REPO_ROOT / "ForeverPort.toc").read_text(encoding="utf-8")
check("## Interface: 16001" in toc_txt, "ForeverPort.toc missing ## Interface: 16001")
check("## Version: 1.2.0" in toc_txt, "ForeverPort.toc must be ## Version: 1.2.0")
check(r"Libs\LibSharedScrollsNetwork-3.0\LibStub\LibStub.lua" in toc_txt, "TOC missing LibStub.lua")
check(r"Libs\LibSharedScrollsNetwork-3.0\LibSharedScrollsNetwork-3.0.lua" in toc_txt, "TOC missing LSSN-3.0")

mit_license = REPO_ROOT / "Libs" / "LibSharedScrollsNetwork-3.0" / "LICENSE"
check(mit_license.exists() and "MIT License" in mit_license.read_text(encoding="utf-8"),
      "Vendored LibSharedScrollsNetwork-3.0 MUST preserve its MIT LICENSE file!")

pkgmeta_txt = (REPO_ROOT / ".pkgmeta").read_text(encoding="utf-8")
check("tests" in pkgmeta_txt, ".pkgmeta must ignore tests/ directory")

core_txt = (REPO_ROOT / "ForeverPortCore.lua").read_text(encoding="utf-8")
for dead_or_arr in ('"LSSN3"', '"LibSharedScrolls"', '"SharedScrolls"', '"LLPN"', '"LPN_NET_V1"'):
    check(dead_or_arr not in core_txt, f"Dead/ARR prefix {dead_or_arr} must not exist in ForeverPortCore.lua!")
check("LeaveChannelByName(" not in core_txt,
      "ForeverPortCore.lua must NEVER call LeaveChannelByName (ADDON_ACTION_BLOCKED on 16001 timers)!")

print("[PASS 1] Static lua_validator (0 errors), TOC v1.2.0, MIT LICENSE & ARR/16001 guardrails verified")

# ============================================================================
# 2. Live WoW: Forever (Interface 16001) Runtime Harness
# ============================================================================
WOW_SIM_LUA = r"""
_G = _G or {}
unpack = unpack or table.unpack
loadstring = loadstring or load
strmatch = string.match
strfind = string.find
strsub = string.sub
strlen = string.len
strlower = string.lower
strupper = string.upper
format = string.format
wipe = function(t) for k in pairs(t) do t[k] = nil end return t end

ForeverPortDB = {}
WOWEngineModules = {}
UISpecialFrames = {}
StaticPopupDialogs = {}
SlashCmdList = {}
STANDARD_TEXT_FONT = "Fonts\\FRIZQT__.TTF"
ACCEPT, DECLINE, CANCEL, OKAY, YES, NO, CLOSE = "Accept", "Decline", "Cancel", "Okay", "Yes", "No", "Close"
NUM_CHAT_WINDOWS = 10
ERR_TRADE_COMPLETE = "Trade complete."
SOUNDKIT = { READY_CHECK = 8960, IG_MAINMENU_OPEN = 850, IG_MAINMENU_CLOSE = 851 }

FORBIDDEN_LOG = {}
SENT_ADDON = {}
SENT_CHAT = {}
JOIN_CALLS = {}
REMOVED_CHAT_CHANNELS = {}
INVITED_UNITS = {}
ACCEPTED_GROUPS = 0
CONFIRMED_SUMMONS = 0
HIDDEN_POPUPS = {}
SHOWN_POPUPS = {}
CHAT_FILTERS = {}
CHAT_LOG = {}
ALL_FRAMES = {}
TIMERS = {}
TICKERS = {}

STATE = {
    nowMono = 1000.0,
    nowWall = 1766760000,
    loggedIn = false,
    inCombat = false,
    isDead = false,
    onTaxi = false,
    isFlying = false,
    isResting = true,
    isAFK = false,
    inInstance = false,
    inGroup = false,
    inRaid = false,
    isGroupLeader = false,
    groupCount = 0,
    faction = "Horde",
    playerName = "Illusorybias",
    playerSecond = "",
    realmName = "WoWForever",
    classLoc = "Mage",
    classFile = "MAGE",
    raceLoc = "Troll",
    raceFile = "Troll",
    level = 60,
    mapID = 1411,
    x = 0.516,
    y = 0.416,
    zone = "Durotar",
    subzone = "Razor Hill",
    scrollCount = 3,
    runeCount = 5,
    knownSpells = { [11417] = true, [11418] = true, [11420] = true, [10059] = true, [11416] = true, [11419] = true },
    aurasBySpell = {},
    channels = {}, -- [slot 1..10] = "ChannelName"
    passwordChannels = {}, -- [lowerName] = true
    partyUnits = {}, -- ["party1"] = { first = "Sarrid", second = "Backwood" }
    summoner = nil,
    canTeleport = true,
}

function issecretvalue(v) return type(v) == "table" and v.__secret == true end
function geterrorhandler() return function(err) error(tostring(err)) end end
function time() return STATE.nowWall end
function GetTime() return STATE.nowMono end
function IsLoggedIn() return STATE.loggedIn == true end
function date(fmt)
    if fmt == "*t" then return { year = 2026, month = 12, day = 26, hour = 14, min = 0, sec = 0 } end
    if fmt == "%H" then return "14" end
    return "2026-12-26"
end
function Ambiguate(name, _)
    if type(name) ~= "string" then return "" end
    return (string.gsub(name, "%-.*$", ""))
end
function GetBuildInfo() return "1.60.1", "71139", "Dec 26 2026", 16001 end
function GetRealmName() return STATE.realmName end
function GetNormalizedRealmName() return STATE.realmName end
function IsInGuild() return true end
function UnitName(u)
    if u == "player" or u == nil then
        if STATE.playerSecond ~= "" then return STATE.playerName, STATE.playerSecond end
        return STATE.playerName, nil
    end
    local pu = STATE.partyUnits[u]
    if pu then return pu.first, pu.second end
    return nil
end
function UnitFullName(u)
    if u == "player" or u == nil then
        local n = (STATE.playerSecond ~= "" and (STATE.playerName .. " " .. STATE.playerSecond)) or STATE.playerName
        return n, STATE.realmName
    end
    local pu = STATE.partyUnits[u]
    if pu then
        local n = (pu.second and pu.second ~= "" and (pu.first .. " " .. pu.second)) or pu.first
        return n, STATE.realmName
    end
    return nil
end
function UnitExists(u)
    if u == "player" then return true end
    return STATE.partyUnits[u] ~= nil
end
function UnitGUID(u)
    if u == "player" or u == nil then return "Player-16001-00ABCD01" end
    if STATE.partyUnits[u] then return "Player-16001-00PARTY" .. tostring(u) end
    return nil
end
function UnitFactionGroup(u)
    if u == "player" or u == nil then return STATE.faction, STATE.faction end
    return STATE.faction, STATE.faction
end
function UnitClass(u) return STATE.classLoc, STATE.classFile, 8 end
function UnitRace(u) return STATE.raceLoc, STATE.raceFile end
function UnitLevel(u) return STATE.level end
function UnitIsAFK(u) return u == "player" and STATE.isAFK == true end
function UnitOnTaxi(u) return u == "player" and STATE.onTaxi == true end
function IsFlying() return STATE.isFlying == true end
function UnitIsDeadOrGhost(u) return u == "player" and STATE.isDead == true end
function IsResting() return STATE.isResting == true end
function InCombatLockdown() return STATE.inCombat == true end
function IsInInstance() return STATE.inInstance == true, (STATE.inInstance and "party" or "none") end
function IsInGroup() return STATE.inGroup == true or STATE.inRaid == true end
function IsInRaid() return STATE.inRaid == true end
function GetNumGroupMembers()
    if STATE.groupCount and STATE.groupCount > 0 then return STATE.groupCount end
    return (STATE.inRaid and 10) or (STATE.inGroup and 2) or 0
end
function UnitIsGroupLeader(u) return u == "player" and STATE.isGroupLeader == true end
function GetZoneText() return STATE.zone end
function GetRealZoneText() return STATE.zone end
function GetSubZoneText() return STATE.subzone end
function GetMinimapZoneText() return STATE.subzone end
function GetBindLocation() return "Orgrimmar" end
function GetMoney() return 5000000 end
function GetPlayerTradeMoney() return 0 end
function GetTargetTradeMoney() return 0 end
function PlayerCanTeleport() return STATE.canTeleport ~= false end
function IsSpellKnown(id) return STATE.knownSpells[id] == true end
function PlaySound() end
function GetCursorPosition() return 500, 500 end
function IsShiftKeyDown() return false end

C_SpellBook = { IsSpellKnown = function(id) return STATE.knownSpells[id] == true end }
C_Spell = {
    GetSpellName = function(id)
        if tonumber(id) == 434752 then return "Scroll of Liminal Passage" end
        return nil
    end,
}
C_Item = {
    GetItemCount = function(id)
        if tonumber(id) == 213548 then return STATE.scrollCount end
        if tonumber(id) == 17032 then return STATE.runeCount end
        return 0
    end,
    GetItemSpell = function(id)
        if tonumber(id) == 213548 then return "Scroll of Liminal Passage", 434752 end
        return nil
    end,
}
GetItemCount = C_Item.GetItemCount
GetItemSpell = C_Item.GetItemSpell

C_UnitAuras = {
    GetPlayerAuraBySpellID = function(spellID)
        return STATE.aurasBySpell[tonumber(spellID)]
    end,
    GetAuraDataByIndex = function(unit, idx, filter)
        if unit ~= "player" then return nil end
        local list = {}
        for _, a in pairs(STATE.aurasBySpell) do table.insert(list, a) end
        table.sort(list, function(a, b) return (a.spellId or 0) < (b.spellId or 0) end)
        return list[idx]
    end,
}

C_Map = {
    GetBestMapForUnit = function() return STATE.mapID end,
    GetPlayerMapPosition = function()
        return { x = STATE.x, y = STATE.y, GetXY = function() return STATE.x, STATE.y end }
    end,
    GetMapInfo = function(mid)
        local names = {
            [1411] = { name = "Durotar", parentMapID = 1414 },
            [1429] = { name = "Elwynn Forest", parentMapID = 1415 },
            [1453] = { name = "Stormwind City", parentMapID = 1429 },
            [1454] = { name = "Orgrimmar", parentMapID = 1411 },
            [1456] = { name = "Thunder Bluff", parentMapID = 1412 },
            [2482] = { name = "Mount Hyjal", parentMapID = 1414 },
            [2521] = { name = "Zephras Isle", parentMapID = 1414 },
            [2548] = { name = "The Riverglades", parentMapID = 1415 },
        }
        local rec = names[tonumber(mid) or 0] or { name = STATE.zone, parentMapID = 0 }
        return { mapID = tonumber(mid) or 0, name = rec.name, parentMapID = rec.parentMapID }
    end,
    CanSetUserWaypointOnMap = function() return true end,
    SetUserWaypoint = function(wp) STATE.lastWaypoint = wp end,
}
UiMapPoint = { CreateFromCoordinates = function(m, x, y) return { uiMapID = m, x = x, y = y } end }
C_SuperTracked = { SetSuperTrackedUserWaypoint = function() end }

C_SummonInfo = {
    GetSummonConfirmSummoner = function() return STATE.summoner end,
    ConfirmSummon = function() CONFIRMED_SUMMONS = CONFIRMED_SUMMONS + 1 end,
}

C_PartyInfo = {
    InviteUnit = function(name) table.insert(INVITED_UNITS, tostring(name)) end,
    LeaveParty = function() STATE.inGroup = false end,
}
InviteUnit = C_PartyInfo.InviteUnit
function AcceptGroup() ACCEPTED_GROUPS = ACCEPTED_GROUPS + 1 end

function StaticPopup_Show(which, textArg1, textArg2, data)
    local rec = { which = which, text1 = textArg1, text2 = textArg2, data = data }
    table.insert(SHOWN_POPUPS, rec)
    return rec
end
function StaticPopup_Hide(which)
    table.insert(HIDDEN_POPUPS, tostring(which))
end

-- Realistic 10-slot WoW Channel Table Mock
function GetChannelName(idOrName)
    if type(idOrName) == "number" then
        local cname = STATE.channels[idOrName]
        if cname then return idOrName, cname end
        return 0, nil
    elseif type(idOrName) == "string" then
        local low = string.lower(idOrName)
        for i = 1, 10 do
            if STATE.channels[i] and string.lower(STATE.channels[i]) == low then
                return i, STATE.channels[i]
            end
        end
        return 0, nil
    end
    return 0, nil
end

function GetChannelList()
    local out = {}
    for i = 1, 10 do
        if STATE.channels[i] then
            table.insert(out, i)
            table.insert(out, STATE.channels[i])
            table.insert(out, false)
        end
    end
    return unpack(out)
end

local function SimJoinChannel(name, password, ...)
    table.insert(JOIN_CALLS, { name = name, password = password, extraCount = select("#", ...) })
    assert(password == nil or password == "", "SECURITY VIOLATION: Channel password passed to JoinChannel!")
    local low = string.lower(tostring(name or ""))
    if STATE.passwordChannels[low] then
        FireEvent("CHANNEL_PASSWORD_REQUEST", name)
        FireEvent("CHAT_MSG_CHANNEL_NOTICE", "WRONG_PASSWORD", "", "", "0. " .. name, "", "", 0, 0, name)
        return 0, name
    end
    local existingId = GetChannelName(name)
    if existingId and existingId > 0 then
        return existingId, name
    end
    for i = 1, 10 do
        if not STATE.channels[i] then
            STATE.channels[i] = name
            FireEvent("CHAT_MSG_CHANNEL_NOTICE", "YOU_JOINED", "", "", tostring(i) .. ". " .. name, "", "", 0, i, name)
            return i, name
        end
    end
    return 0, nil
end
JoinTemporaryChannel = SimJoinChannel
JoinChannelByName = SimJoinChannel

function ChatFrame_RemoveChannel(chatFrame, chanName)
    local fn = (type(chatFrame) == "table" and chatFrame._name) or "ChatFrame"
    REMOVED_CHAT_CHANNELS[fn .. ":" .. string.lower(tostring(chanName))] = true
end
function ChatFrame_AddMessageEventFilter(ev, fn)
    CHAT_FILTERS[ev] = CHAT_FILTERS[ev] or {}
    table.insert(CHAT_FILTERS[ev], fn)
end

C_ChatInfo = {
    RegisterAddonMessagePrefix = function() return true end,
    SendAddonMessage = function(prefix, payload, dist, target)
        table.insert(SENT_ADDON, {
            prefix = tostring(prefix),
            payload = tostring(payload),
            dist = tostring(dist or ""),
            target = target,
        })
        return true
    end,
}
function SendChatMessage(msg, chatType, _, target)
    table.insert(SENT_CHAT, { msg = tostring(msg), chatType = tostring(chatType or ""), target = target })
end

C_Timer = {
    After = function(sec, fn)
        table.insert(TIMERS, { due = STATE.nowMono + (tonumber(sec) or 0), fn = fn, ran = false })
    end,
    NewTicker = function(sec, fn)
        local t = { sec = sec, fn = fn, cancelled = false }
        function t:Cancel() self.cancelled = true end
        table.insert(TICKERS, t)
        return t
    end,
}

function FlushTimers(advanceSecs)
    if advanceSecs and advanceSecs > 0 then
        STATE.nowMono = STATE.nowMono + advanceSecs
        STATE.nowWall = STATE.nowWall + math.floor(advanceSecs)
    end
    local progressed = true
    while progressed do
        progressed = false
        for i = 1, #TIMERS do
            local t = TIMERS[i]
            if (not t.ran) and t.due <= STATE.nowMono then
                t.ran = true
                progressed = true
                t.fn()
            end
        end
    end
end

local function NewWidget(frameType, name, parent, template)
    local w = {
        _type = frameType,
        _name = name,
        _parent = parent,
        _template = tostring(template or ""),
        _shown = true,
        _width = 100,
        _height = 24,
        _alpha = 1.0,
        _strata = (parent and parent._strata) or "MEDIUM",
        _level = ((parent and parent._level) or 5) + 1,
        _points = {},
        _scripts = {},
        _events = {},
        _attrs = {},
        _children = {},
        _regions = {},
        _text = "",
        _enabled = true,
        _checked = false,
    }
    if parent and type(parent._children) == "table" then table.insert(parent._children, w) end

    function w:IsForbidden() return false end
    function w:GetName() return self._name end
    function w:GetObjectType() return self._type end
    function w:GetParent() return self._parent end
    function w:SetParent(p) self._parent = p end
    function w:GetChildren() return unpack(self._children) end
    function w:IsShown() return self._shown == true end
    function w:IsVisible() return self._shown == true end
    function w:Show()
        local wasHidden = not self._shown
        self._shown = true
        if wasHidden and self._scripts["OnShow"] then self._scripts["OnShow"](self) end
    end
    function w:Hide()
        local wasShown = self._shown
        self._shown = false
        if wasShown and self._scripts["OnHide"] then self._scripts["OnHide"](self) end
    end
    function w:SetShown(v) if v then self:Show() else self:Hide() end end
    function w:SetSize(a, b) self._explicitWidth = true; self._width = tonumber(a) or self._width; self._height = tonumber(b) or self._height end
    function w:SetWidth(a) self._explicitWidth = true; self._width = tonumber(a) or self._width end
    function w:SetHeight(b) self._height = tonumber(b) or self._height end
    function w:GetWidth() return self._width end
    function w:GetHeight() return self._height end
    function w:GetSize() return self._width, self._height end
    function w:SetAlpha(a) self._alpha = tonumber(a) or 1 end
    function w:GetAlpha() return self._alpha end
    function w:SetScale() end
    function w:GetScale() return 1.0 end
    function w:GetEffectiveScale() return 1.0 end
    function w:SetFrameStrata(s) self._strata = s end
    function w:GetFrameStrata() return self._strata end
    function w:SetFrameLevel(l) self._level = tonumber(l) or self._level end
    function w:GetFrameLevel() return self._level end
    function w:SetToplevel() end
    function w:Raise() end
    function w:Lower() end
    function w:SetClampedToScreen() end
    function w:SetMovable() end
    function w:EnableMouse() end
    function w:EnableMouseWheel() end
    function w:RegisterForDrag() end
    function w:RegisterForClicks() end
    function w:StartMoving() end
    function w:StopMovingOrSizing() end
    function w:SetClipsChildren() end
    function w:SetHitRectInsets() end
    function w:SetScrollChild(c) self._scrollChild = c end
    function w:GetScrollChild() return self._scrollChild end
    function w:SetVerticalScroll() end
    function w:GetVerticalScroll() return 0 end
    function w:UpdateScrollChildRect() end
    function w:SetBackdrop(b) self._backdrop = b end
    function w:SetBackdropColor(...) self._bgColor = { ... } end
    function w:SetBackdropBorderColor(...) self._borderColor = { ... } end
    function w:SetAttribute(k, v) self._attrs[k] = v end
    function w:GetAttribute(k) return self._attrs[k] end
    function w:SetID(id) self._id = id end
    function w:GetID() return self._id or 0 end
    function w:ClearAllPoints() self._points = {} end
    function w:SetPoint(point, relTo, relPoint, x, y)
        if type(relTo) == "number" or relTo == nil then
            y = relPoint; x = relTo; relTo = self._parent or UIParent; relPoint = point
        elseif type(relPoint) == "number" then
            y = x; x = relPoint; relPoint = point
        end
        if type(relTo) == "string" then relTo = _G[relTo] or self._parent or UIParent end
        table.insert(self._points, {
            point = tostring(point or "CENTER"),
            relTo = relTo or self._parent or UIParent,
            relPoint = tostring(relPoint or point or "CENTER"),
            x = tonumber(x) or 0,
            y = tonumber(y) or 0,
        })
    end
    function w:SetAllPoints(relTo)
        relTo = relTo or self._parent or UIParent
        self._points = {
            { point = "TOPLEFT", relTo = relTo, relPoint = "TOPLEFT", x = 0, y = 0 },
            { point = "BOTTOMRIGHT", relTo = relTo, relPoint = "BOTTOMRIGHT", x = 0, y = 0 },
        }
    end
    function w:GetNumPoints() return #self._points end
    function w:GetPoint(i)
        local p = self._points[i or 1]
        if not p then return "CENTER", UIParent, "CENTER", 0, 0 end
        return p.point, p.relTo, p.relPoint, p.x, p.y
    end
    function w:GetCenter() return 800, 450 end
    function w:GetLeft() return 500 end
    function w:GetRight() return 700 end
    function w:GetTop() return 500 end
    function w:GetBottom() return 400 end
    function w:SetScript(ev, fn) self._scripts[ev] = fn end
    function w:GetScript(ev) return self._scripts[ev] end
    function w:HookScript(ev, fn)
        local prev = self._scripts[ev]
        if prev then self._scripts[ev] = function(...) prev(...); fn(...) end else self._scripts[ev] = fn end
    end
    function w:RegisterEvent(ev) self._events[ev] = true end
    function w:RegisterUnitEvent(ev) self:RegisterEvent(ev) end
    function w:UnregisterEvent(ev) self._events[ev] = nil end
    function w:UnregisterAllEvents() self._events = {} end
    function w:SetText(t)
        self._text = tostring(t or "")
        if self._fs then self._fs._text = self._text end
        if self._type == "FontString" and not self._explicitWidth then
            local plain = (string.gsub((string.gsub(self._text, "|T[^|]*|t", "*")), "|c%x%x%x%x%x%x%x%x", ""))
            plain = (string.gsub(plain, "|r", ""))
            self._width = math.max(8, #plain * 6.5)
        end
    end
    function w:SetFormattedText(fmt, ...) self:SetText(string.format(fmt, ...)) end
    function w:GetText() return self._text or "" end
    function w:GetStringWidth() return #(self._text or "") * 6.5 end
    function w:GetUnboundedStringWidth() return #(self._text or "") * 6.5 end
    function w:GetStringHeight() return 14 end
    function w:SetTextColor() end
    function w:SetFont() end
    function w:GetFont() return STANDARD_TEXT_FONT, 12, "" end
    function w:SetFontObject() end
    function w:SetJustifyH() end
    function w:SetJustifyV() end
    function w:SetWordWrap() end
    function w:SetNonSpaceWrap() end
    function w:SetMaxLines() end
    function w:SetMaxLetters() end
    function w:SetAutoFocus() end
    function w:SetNumeric() end
    function w:SetMultiLine() end
    function w:HighlightText() end
    function w:SetCursorPosition() end
    function w:SetTextInsets() end
    function w:ClearFocus() end
    function w:HasFocus() return false end
    function w:SetEnabled(v) self._enabled = (v ~= false) end
    function w:Enable() self._enabled = true end
    function w:Disable() self._enabled = false end
    function w:IsEnabled() return self._enabled ~= false end
    function w:SetChecked(v) self._checked = (v == true or v == 1) end
    function w:GetChecked() return self._checked == true end
    function w:Click(btn)
        if self._scripts["OnClick"] then self._scripts["OnClick"](self, btn or "LeftButton") end
    end
    function w:SetTexture(t) self._texture = t end
    function w:GetTexture() return self._texture end
    function w:SetColorTexture(r, g, b, a) self._colorTex = { r, g, b, a } end
    function w:SetVertexColor() end
    function w:SetTexCoord() end
    function w:SetBlendMode() end
    function w:SetDesaturated() end
    function w:SetRotation() end
    function w:SetNormalTexture() end
    function w:SetPushedTexture() end
    function w:SetHighlightTexture() end
    function w:SetDisabledTexture() end
    function w:SetNormalFontObject() end
    function w:SetHighlightFontObject() end
    function w:SetDisabledFontObject() end

    if frameType == "GameTooltip" then
        function w:SetOwner() end
        function w:GetOwner() return nil end
        function w:ClearLines() end
        function w:AddLine() end
        function w:AddDoubleLine() end
        function w:NumLines() return 0 end
    end

    function w:CreateTexture(rName)
        local tex = NewWidget("Texture", rName, self)
        table.insert(self._regions, tex)
        if rName then _G[rName] = tex end
        return tex
    end
    function w:CreateFontString(rName)
        local fs = NewWidget("FontString", rName, self)
        fs._height = 14
        table.insert(self._regions, fs)
        if rName then _G[rName] = fs end
        return fs
    end
    function w:GetFontString()
        if not self._fs then self._fs = self:CreateFontString(nil) end
        return self._fs
    end

    for k, fn in pairs(w) do
        if type(k) == "string" and string.sub(k, 1, 1) ~= "_" and type(fn) == "function" then
            local origFn = fn
            w[k] = function(selfArg, ...)
                assert(rawequal(selfArg, w),
                    string.format("Dot '.' used instead of colon ':' on C++ widget method %s:%s(...)!", tostring(w._name or w._type), k))
                return origFn(selfArg, ...)
            end
        end
    end

    if name then _G[name] = w end
    table.insert(ALL_FRAMES, w)
    return w
end

UIParent = NewWidget("Frame", "UIParent", nil)
UIParent:SetSize(1600, 900)
UIParent._points = { { point = "TOPLEFT", relTo = nil, relPoint = "TOPLEFT", x = 0, y = 0 } }
Minimap = NewWidget("Frame", "Minimap", UIParent); Minimap:SetSize(140, 140)
GameTooltip = NewWidget("GameTooltip", "GameTooltip", UIParent)
DEFAULT_CHAT_FRAME = { AddMessage = function(_, msg) table.insert(CHAT_LOG, tostring(msg)) end }
for i = 1, NUM_CHAT_WINDOWS do
    _G["ChatFrame" .. i] = { _name = "ChatFrame" .. i, AddMessage = DEFAULT_CHAT_FRAME.AddMessage }
end

LFGParentFrame = NewWidget("Frame", "LFGParentFrame", UIParent); LFGParentFrame:SetSize(384, 512); LFGParentFrame:Hide()
LFGParentFrameTab1 = NewWidget("Button", "LFGParentFrameTab1", LFGParentFrame); LFGParentFrameTab1:SetSize(46, 48)
LFGParentFrameTab2 = NewWidget("Button", "LFGParentFrameTab2", LFGParentFrame); LFGParentFrameTab2:SetSize(46, 48)
LFGListingFrame = NewWidget("Frame", "LFGListingFrame", LFGParentFrame); LFGListingFrame:SetSize(348, 420)
LFGListingFrame.Inset = NewWidget("Frame", nil, LFGListingFrame); LFGListingFrame.Inset:SetSize(338, 396)

function CreateFrame(frameType, name, parent, template)
    return NewWidget(frameType, name, parent or UIParent, template)
end
function RegisterStateDriver() end
function UnregisterStateDriver() end

function FireEvent(ev, ...)
    for _, f in ipairs(ALL_FRAMES) do
        if f._events and f._events[ev] and type(f._scripts["OnEvent"]) == "function" then
            f._scripts["OnEvent"](f, ev, ...)
        end
    end
end

function TickAllOnUpdates(dt)
    for _, f in ipairs(ALL_FRAMES) do
        if type(f._scripts["OnUpdate"]) == "function" then
            f._scripts["OnUpdate"](f, dt or 1.1)
        end
    end
end

function ResolveFrameRects(rootFrame)
    local cache, visiting = {}, {}
    local function anchorCoord(rect, pt)
        local l, t, r, b = rect.left, rect.top, rect.right, rect.bottom
        local cx, cy = (l + r) * 0.5, (t + b) * 0.5
        if pt == "TOPLEFT" then return l, t
        elseif pt == "TOP" then return cx, t
        elseif pt == "TOPRIGHT" then return r, t
        elseif pt == "LEFT" then return l, cy
        elseif pt == "CENTER" then return cx, cy
        elseif pt == "RIGHT" then return r, cy
        elseif pt == "BOTTOMLEFT" then return l, b
        elseif pt == "BOTTOM" then return cx, b
        elseif pt == "BOTTOMRIGHT" then return r, b
        end
        return cx, cy
    end
    local function solve(w)
        if w == nil or w == UIParent then return { left = 0, top = 0, right = 1600, bottom = 900 } end
        if cache[w] then return cache[w] end
        if visiting[w] then return { left = 0, top = 0, right = w._width or 100, bottom = w._height or 24 } end
        visiting[w] = true
        local width, height = tonumber(w._width) or 100, tonumber(w._height) or 24
        local left, top, right, bottom = nil, nil, nil, nil
        for _, p in ipairs(w._points or {}) do
            local refRect = solve(p.relTo or w._parent or UIParent)
            local rx, ry = anchorCoord(refRect, p.relPoint)
            local ax, ay = rx + (tonumber(p.x) or 0), ry - (tonumber(p.y) or 0)
            local pt = p.point
            if string.find(pt, "LEFT", 1, true) then left = ax
            elseif string.find(pt, "RIGHT", 1, true) then right = ax
            else left = ax - width * 0.5; right = ax + width * 0.5 end
            if string.find(pt, "TOP", 1, true) then top = ay
            elseif string.find(pt, "BOTTOM", 1, true) then bottom = ay
            else top = ay - height * 0.5; bottom = ay + height * 0.5 end
        end
        if left and not right then right = left + width end
        if right and not left then left = right - width end
        if top and not bottom then bottom = top + height end
        if bottom and not top then top = bottom - height end
        if not left then left, right = 400, 400 + width end
        if not top then top, bottom = 200, 200 + height end
        local res = { left = left, top = top, right = right, bottom = bottom }
        cache[w] = res; visiting[w] = nil
        return res
    end
    local overlaps = {}
    local function inspectParent(p)
        local interactive = {}
        for _, ch in ipairs(p._children or {}) do
            if ch._shown and (ch._type == "Button" or ch._type == "CheckButton" or ch._type == "EditBox" or ch._type == "Slider") then
                table.insert(interactive, ch)
            end
            if ch._shown then inspectParent(ch) end
        end
        for i = 1, #interactive do
            for j = i + 1, #interactive do
                local a, b = interactive[i], interactive[j]
                local ra, rb = solve(a), solve(b)
                local ix = math.min(ra.right, rb.right) - math.max(ra.left, rb.left)
                local iy = math.min(ra.bottom, rb.bottom) - math.max(ra.top, rb.top)
                if ix > 0.5 and iy > 0.5 then
                    table.insert(overlaps, string.format("%s <-> %s (%.1fx%.1f)",
                        tostring(a._name or a._text or a._type), tostring(b._name or b._text or b._type), ix, iy))
                end
            end
        end
    end
    solve(rootFrame)
    inspectParent(rootFrame)
    return overlaps
end
"""


def parse_toc_files(toc_path: Path) -> list[Path]:
    files = []
    for raw in toc_path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or not line.lower().endswith(".lua"):
            continue
        files.append(toc_path.parent / line.replace("\\", "/"))
    return files


def boot_foreverport() -> LuaRuntime:
    rt = LuaRuntime(unpack_returned_tuples=True)
    rt.execute(WOW_SIM_LUA)
    load_fn = rt.eval("load or loadstring")
    ns = rt.table()
    for lf in parse_toc_files(REPO_ROOT / "ForeverPort.toc"):
        load_fn(lf.read_text(encoding="utf-8"), f"@{lf.name}")("ForeverPort", ns)
    return rt


# ============================================================================
# 3. /1 General Wait Guard, 2-Spare-Slot Cap Guard, ChatFrame Hiding & Password Abort
# ============================================================================
lua = boot_foreverport()
lua.execute("""
STATE.loggedIn = true
-- Slot 1 (/1 General) NOT joined yet!
FireEvent("PLAYER_LOGIN")
FireEvent("PLAYER_ENTERING_WORLD")
FlushTimers(2.0)
""")
check(int(lua.eval("#JOIN_CALLS")) == 0,
      "ForeverPort MUST wait for /1 General (GetChannelName(1) > 0) before joining any hidden channel!")
check(lua.eval("ForeverPort:AreStandardChannelsReady()") is False, "AreStandardChannelsReady must be False before /1 General")

# Now /1 General, /2 Trade, /3 LocalDefense join (3 channels used, 7 free slots):
lua.execute("""
STATE.channels[1] = "General - Durotar"
STATE.channels[2] = "Trade - City"
STATE.channels[3] = "LocalDefense - Durotar"
FireEvent("CHAT_MSG_CHANNEL_NOTICE", "YOU_JOINED", "", "", "1. General - Durotar", "", "", 0, 1, "General - Durotar")
FlushTimers(9.0)
TickAllOnUpdates(1.2)
""")
check(lua.eval("ForeverPort.bridgeStates.FP") == "CONNECTED", "FP channel ForeverPortH must join once /1 General is ready")
check(lua.eval("ForeverPort.bridgeStates.LSSN") == "CONNECTED", "LSSN LiminalPassageNet must join once /1 General is ready")
check(lua.eval("ForeverPort.bridgeStates.MAGELINK") == "CONNECTED", "Zero-slot MageLink WHISPER bridge must be CONNECTED")
check(lua.eval("ForeverPort.bridgeStates.PTX") == "CONNECTED", "PortaxiNet must join while >= 2 spare slots remain")
check(lua.eval("ForeverPort.bridgeStates.PTAXI") == "CONNECTED", "PortalTaxi must join while >= 2 spare slots remain")
# After 3 standard + 4 addon channels (ForeverPortH, LiminalPassageNet, PortaxiNet, PortalTaxi) = 7 used, 3 free -> LIMPASS joins (8 used, 2 free!)
check(lua.eval("ForeverPort.bridgeStates.LIMPASS") == "CONNECTED", "LiminalPassage must join as 8th channel leaving 2 free slots")
check(int(lua.eval("ForeverPort:GetFreeChannelSlots()")) == 2,
      f"Channel budget guard MUST preserve >= 2 free slots out of 10, got {lua.eval('ForeverPort:GetFreeChannelSlots()')}")

# Verify all hidden addon channels were removed across ChatFrame1..ChatFrame10 and chat notice filter suppresses spam!
for cf_i in range(1, 11):
    for ch in ("foreverporth", "portaxinet", "portaltaxi", "liminalpassage"):
        check(bool(lua.eval(f'REMOVED_CHAT_CHANNELS["ChatFrame{cf_i}:{ch}"] == true')),
              f"ChatFrame_RemoveChannel missing for ChatFrame{cf_i}:{ch}")
check(bool(lua.eval("""
(function()
    for _, fn in ipairs(CHAT_FILTERS["CHAT_MSG_CHANNEL_NOTICE"] or {}) do
        if fn(DEFAULT_CHAT_FRAME, "CHAT_MSG_CHANNEL_NOTICE", "YOU_JOINED", "", "", "4. ForeverPortH", "", "", 0, 4, "ForeverPortH") then
            return true
        end
    end
    return false
end)()
""")), "Hidden channel CHAT_MSG_CHANNEL_NOTICE filter must suppress YOU_JOINED spam for ForeverPort channels!")

# Verify 2-Spare-Slot Cap Guard when user already occupies 7 custom channels (only 3 free slots!):
lua_cap = boot_foreverport()
lua_cap.execute("""
STATE.loggedIn = true
for i = 1, 7 do STATE.channels[i] = "UserChan" .. i end
STATE.passwordChannels["portaltaxi"] = true -- Simulate rogue player password-locking PortalTaxi!
FireEvent("PLAYER_LOGIN")
FlushTimers(2.0)
TickAllOnUpdates(1.2)
""")
# 7 user channels + ForeverPortH (slot 8) -> 2 free slots left! LSSN SetSpareSlots(2) + PTX + PTAXI + LIMPASS must ALL hold back!
check(lua_cap.eval("ForeverPort.bridgeStates.FP") == "CONNECTED", "Primary ForeverPortH must join in slot 8")
check(lua_cap.eval("ForeverPort.bridgeStates.PTX") == "SKIPPED_SLOTS", "PTX must yield with SKIPPED_SLOTS when free == 2")
check(lua_cap.eval("ForeverPort.bridgeStates.LIMPASS") == "SKIPPED_SLOTS", "LIMPASS must yield with SKIPPED_SLOTS when free == 2")
check(int(lua_cap.eval("ForeverPort:GetFreeChannelSlots()")) >= 2, "2-Spare-Slot Cap Guard must leave >= 2 free slots!")

# Test Rogue Password-Locked Channel Abort (Zero password bypass + hides CHAT_CHANNEL_PASSWORD):
lua_pw = boot_foreverport()
lua_pw.execute("""
STATE.loggedIn = true
STATE.channels[1] = "General - Durotar"
STATE.passwordChannels["portaxinet"] = true
FireEvent("PLAYER_LOGIN")
FlushTimers(2.0)
""")
check(lua_pw.eval("ForeverPort.bridgeStates.PTX") == "OFF_LIMITS_PASSWORD",
      "Rogue password-locked channel MUST immediately be marked OFF_LIMITS_PASSWORD!")
check(bool(lua_pw.eval("""
(function()
    for _, p in ipairs(HIDDEN_POPUPS) do if p == "CHAT_CHANNEL_PASSWORD" then return true end end
    return false
end)()
""")), "Rogue password prompt MUST call StaticPopup_Hide('CHAT_CHANNEL_PASSWORD')!")

print("[PASS 2] /1 General wait, 2-spare-slot cap guard, ChatFrame1..10 hiding & OFF_LIMITS_PASSWORD abort verified")

# ============================================================================
# 4. Official MIT LibSharedScrollsNetwork-3.0 (r9) Two-Way Bridge & Deduplication
# ============================================================================
# 4A. Inbound LSSN H^1^... beacon (including neutral Powderfuse Port 2548 & dual-addon host deduplication!)
lua.execute("""
-- Peer 1: Standalone LSSN host resting at Powderfuse Port (The Riverglades, mapID 2548)
FireEvent("CHAT_MSG_ADDON", "LiminalPassage", "H^1^The Riverglades^Powderfuse Port^WARRIOR^60^Horde^15^1^1^a^^2548^482^614", "CHANNEL", "Kaelen Stone-WoWForever")
-- Peer 2: Dual-addon host broadcasting BOTH native ForeverPort (with 5-star history & 50s Tip) AND LSSN!
FireEvent("CHAT_MSG_ADDON", "FPORT1", "H|kal_razorhill|ARCANE|TIP|5000|1|50|10|24|MAGE|1.2.0|1|0|0|0|0099AA11", "CHANNEL", "Zuljin Firebrand")
FireEvent("CHAT_MSG_ADDON", "LiminalPassage", "H^1^Durotar^Razor Hill^MAGE^60^Horde^10^1^1^a^^1411^516^416", "CHANNEL", "Zuljin Firebrand")
""")
check(lua.eval('ForeverPort.liveHosts["kaelen stone"] ~= nil and ForeverPort.liveHosts["kaelen stone"].source == "LSSN"'),
      "LSSN H^1^ beacon must populate liveHosts with source == 'LSSN'")
check(lua.eval('ForeverPort.liveHosts["kaelen stone"].innID') == "rg_powderfuse",
      f"Powderfuse Port (2548) must match rg_powderfuse, got {lua.eval('ForeverPort.liveHosts[\"kaelen stone\"].innID')}")
check(lua.eval('ForeverPort.liveHosts["zuljin firebrand"].source == "FP" and ForeverPort.liveHosts["zuljin firebrand"].alsoOnLSSN == true'),
      "Dual-addon host running ForeverPort + LSSN must deduplicate into 1 row keeping source='FP', starCount=10 & alsoOnLSSN=true!")
check(int(lua.eval('ForeverPort.liveHosts["zuljin firebrand"].feeCopper')) == 5000,
      "Deduplicated dual-addon row must preserve native ForeverPort feeCopper (5000)")

# 4B. Outbound Traveler -> LSSN Host (Ask -> Y^1^ -> PARTY_INVITE_REQUEST -> deferred GROUP_ROSTER_UPDATE popup hide -> Arrived!)
lua.execute("""
-- Non-Mage guard test first:
STATE.classFile = "WARRIOR"
SENT_ADDON = {}
local blockedNonMage = ForeverPort:RequestPort(ForeverPort.liveHosts["kaelen stone"])
assert(blockedNonMage == false, "Non-Mage must be blocked from LSSN Ask with clear notice (Scroll 213548 is Mage-only)")
STATE.classFile = "MAGE"

SENT_ADDON = {}
ACCEPTED_GROUPS = 0
HIDDEN_POPUPS = {}
local okAsk = ForeverPort:RequestPort(ForeverPort.liveHosts["kaelen stone"])
assert(okAsk == true, "Mage RequestPort on LSSN host must succeed")
""")
ask_pkt = lua.eval("""
(function()
    for _, m in ipairs(SENT_ADDON) do
        if m.prefix == "LiminalPassage" and m.dist == "WHISPER" and string.sub(m.payload, 1, 4) == "A^1^" then
            return m.payload
        end
    end
    return nil
end)()
""")
check(ask_pkt is not None and "Kaelen Stone" in str(lua.eval("ForeverPort.activeHop.hostName")),
      f"RequestPort on LSSN host must send LiminalPassage A^1^ whisper to full two-word Forever name, got {ask_pkt}")
ask_code = str(ask_pkt).split("^")[2]

lua.execute(f"""
FireEvent("CHAT_MSG_ADDON", "LiminalPassage", "Y^1^{ask_code}", "WHISPER", "Kaelen Stone-WoWForever")
FireEvent("PARTY_INVITE_REQUEST", "Kaelen Stone")
""")
check(int(lua.eval("ACCEPTED_GROUPS")) >= 1, "Traveler must auto-accept PARTY_INVITE_REQUEST from Answered LSSN host")
check(not bool(lua.eval("""
(function()
    for _, p in ipairs(HIDDEN_POPUPS) do if p == "PARTY_INVITE" then return true end end
    return false
end)()
""")), "CRITICAL 16001 GUARD: Must NOT call StaticPopup_Hide('PARTY_INVITE') before GROUP_ROSTER_UPDATE confirms group join!")

lua.execute("""
STATE.inGroup = true
STATE.groupCount = 2
STATE.partyUnits["party1"] = { first = "Kaelen", second = "Stone" }
FireEvent("GROUP_ROSTER_UPDATE")
""")
check(bool(lua.eval("""
(function()
    for _, p in ipairs(HIDDEN_POPUPS) do if p == "PARTY_INVITE" then return true end end
    return false
end)()
""")), "GROUP_ROSTER_UPDATE must hide PARTY_INVITE popup once grouped!")
check(lua.eval("ForeverPort.activeHop.hostPartyUnit") == "party1", "GROUP_ROSTER_UPDATE must resolve party1 for Kaelen Stone")

lua.execute("""
SENT_ADDON = {}
ForeverPort:CompleteActiveHop()
""")
check(bool(lua.eval(f"""
(function()
    for _, m in ipairs(SENT_ADDON) do
        if m.prefix == "LiminalPassage" and m.dist == "WHISPER" and m.payload == "D^1^{ask_code}" then
            return true
        end
    end
    return false
end)()
""")), "Completing LSSN Traveler hop must notify host via hosts:Arrived (D^1^<id>)!")

# 4C. Outbound Host -> LSSN Traveler (SetOpen, SetInviteCheck Auto-Accept vs Manual Popup vs Private Ignore, Coming, Arrived!)
lua.execute("""
STATE.inGroup = false
STATE.groupCount = 0
STATE.partyUnits = {}
ForeverPort.activeHop = nil
ForeverPort:GetSettings().autoAcceptInInn = true
ForeverPort:AddPrivateIgnore("Griefmage")
local started = ForeverPort:StartHosting(true)
assert(started == true, "StartHosting in Razor Hill Inn must succeed")
FlushTimers(2.0)
TickAllOnUpdates(1.2)

-- Ignored LSSN requester -> declined (0 invites)
INVITED_UNITS = {}
SENT_ADDON = {}
FireEvent("CHAT_MSG_ADDON", "LiminalPassage", "A^1^bad00001^Orgrimmar^60^MAGE^1", "WHISPER", "Griefmage")
""")
check(int(lua.eval("#INVITED_UNITS")) == 0, "Privately ignored LSSN visitor must NOT be invited!")

lua.execute("""
-- Valid LSSN requester with Auto-Accept ON -> immediate Y^1^ + InviteUnit + Coming activeHop -> D^1^ completes hop!
INVITED_UNITS = {}
SENT_ADDON = {}
FlushTimers(2.0)
FireEvent("CHAT_MSG_ADDON", "LiminalPassage", "A^1^good0002^Orgrimmar^60^MAGE^1", "WHISPER", "Arcane Wanderer")
FlushTimers(2.0)
""")
check(bool(lua.eval('INVITED_UNITS[1] == "Arcane Wanderer"')),
      f"LSSN Host with Auto-Accept ON must invite 'Arcane Wanderer', got {dict(lua.globals().INVITED_UNITS)}")
check(bool(lua.eval('ForeverPort.activeHop and ForeverPort.activeHop.isHostSide and ForeverPort.activeHop.bridgeProtocol == "LSSN"')),
      "LSSN Coming callback must create host-side activeHop")
lua.execute("""
local portsBefore = ForeverPort:GetDB().personal.portsHosted or 0
FireEvent("CHAT_MSG_ADDON", "LiminalPassage", "D^1^good0002", "WHISPER", "Arcane Wanderer")
assert((ForeverPort:GetDB().personal.portsHosted or 0) == portsBefore + 1, "LSSN D^1^ Arrived must increment portsHosted!")

-- Auto-Accept OFF -> FOREVERPORT_EXTERNAL_VISIT popup (Decline sends N^1^...^busy)
ForeverPort:GetSettings().autoAcceptInInn = false
SHOWN_POPUPS = {}
SENT_ADDON = {}
FireEvent("CHAT_MSG_ADDON", "LiminalPassage", "A^1^askpop03^Orgrimmar^60^MAGE^1", "WHISPER", "Polite Scholar")
assert(#SHOWN_POPUPS >= 1 and SHOWN_POPUPS[#SHOWN_POPUPS].which == "FOREVERPORT_EXTERNAL_VISIT",
       "Auto-Accept OFF must prompt FOREVERPORT_EXTERNAL_VISIT!")
StaticPopupDialogs["FOREVERPORT_EXTERNAL_VISIT"].OnCancel(nil, SHOWN_POPUPS[#SHOWN_POPUPS].data, "clicked")
""")
check(bool(lua.eval("""
(function()
    for _, m in ipairs(SENT_ADDON) do
        if m.prefix == "LiminalPassage" and m.payload == "N^1^askpop03^busy" then return true end
    end
    return false
end)()
""")), "Declining FOREVERPORT_EXTERNAL_VISIT must answer LSSN visitor with N^1^<id>^busy!")

print("[PASS 3] Official MIT LibSharedScrollsNetwork-3.0 2-way Traveler + Host flows & FPORT1 deduplication verified")

# ============================================================================
# 5. MageLink (0-Slot WHISPER), Portaxi (PTX), PortalTaxi (PTAXI) & LIMPASS Bridges
# ============================================================================
# 5A. MageLink (P:<areaID> -> S:1:1:1 & R:<areaID> -> InviteUnit)
lua.execute("""
ForeverPort:GetSettings().autoAcceptInInn = true
SENT_ADDON = {}
INVITED_UNITS = {}
-- AreaID 362 == Razor Hill (matches our currentInn dur_razorhill!); AreaID 14 == Durotar parent zone; AreaID 87 == Goldshire (not our town)
FireEvent("CHAT_MSG_ADDON", "MageLink", "P:362", "WHISPER", "Blinkbuddy")
FireEvent("CHAT_MSG_ADDON", "MageLink", "P:87", "WHISPER", "Blinkbuddy")
FireEvent("CHAT_MSG_ADDON", "MageLink", "R:362", "WHISPER", "Blinkbuddy")
""")
check(bool(lua.eval("""
(function()
    local gotMatch, gotOther = false, false
    for _, m in ipairs(SENT_ADDON) do
        if m.prefix == "MageLink" and m.payload == "S:1:1:1" then gotMatch = true end
        if m.prefix == "MageLink" and m.payload == "S:1:1:0" then gotOther = true end
    end
    return gotMatch and gotOther
end)()
""")), "MageLink P:362 must reply S:1:1:1 in Razor Hill and P:87 must reply S:1:1:0!")
check(bool(lua.eval('INVITED_UNITS[1] == "Blinkbuddy" and ForeverPort.activeHop.bridgeProtocol == "MAGELINK"')),
      "MageLink R:362 must auto-invite requester when hosting in Razor Hill with Auto-Accept ON!")

# 5B. Portaxi (PTX: HOST|1, UNHOST|1, HELLO|1 City Taxi, and 2-way HOP|1 <-> HOPOK|1)
lua.execute("""
ForeverPort:StopHosting(true)
-- Inbound Portaxi Inn Host + Portaxi City Portal Seller
FireEvent("CHAT_MSG_ADDON", "PTX", "HOST|1|Horde|60|The Barrens|The Crossroads||1", "CHANNEL", "Texastaxi")
FireEvent("CHAT_MSG_ADDON", "PTX", "HELLO|1|Horde|MAGE|60|Orgrimmar Bank|OG,UC,TB|COME:20000,PICK:12500|10|5", "CHANNEL", "Portalmaker")
""")
check(lua.eval('ForeverPort.liveHosts["texastaxi"] and ForeverPort.liveHosts["texastaxi"].source == "PTX" and ForeverPort.liveHosts["texastaxi"].innID == "kal_crossroads"'),
      "PTX HOST|1 must map The Crossroads into kal_crossroads with source='PTX'")
check(lua.eval('ForeverPort.liveHosts["portal:portalmaker"] and ForeverPort.liveHosts["portal:portalmaker"].feeCopper == 12500'),
      "PTX HELLO|1 must map OG,UC,TB city portals with PICK:12500 copper!")

# Traveler requests Portaxi Inn-Hop -> sends HOP|1|<reqId>|60 -> receives HOPOK|1|<reqId> -> Traveler invites Host!
lua.execute("""
SENT_ADDON = {}
INVITED_UNITS = {}
local okPtx = ForeverPort:RequestPort(ForeverPort.liveHosts["texastaxi"])
assert(okPtx == true, "RequestPort on PTX host must succeed")
local reqId = ForeverPort.activeHop.ptxReqId
FireEvent("CHAT_MSG_ADDON", "PTX", "HOPOK|1|" .. reqId, "WHISPER", "Texastaxi")
""")
check(bool(lua.eval('INVITED_UNITS[1] == "Texastaxi" and ForeverPort.activeHop.hostAccepted == true')),
      "On Portaxi HOPOK|1, Traveler MUST send party invite (InviteUnit) to Portaxi Host!")

# Host receives Portaxi HOP|1 -> replies HOPOK|1 & pre-approves incoming PARTY_INVITE_REQUEST!
lua.execute("""
ForeverPort.activeHop = nil
ForeverPort:StartHosting(true)
SENT_ADDON = {}
ACCEPTED_GROUPS = 0
FireEvent("CHAT_MSG_ADDON", "PTX", "HOP|1|rider:h77|60", "WHISPER", "Ridermage")
FireEvent("PARTY_INVITE_REQUEST", "Ridermage")
""")
check(bool(lua.eval("""
(function()
    for _, m in ipairs(SENT_ADDON) do
        if m.prefix == "PTX" and m.payload == "HOPOK|1|rider:h77" then return true end
    end
    return false
end)()
""")) and int(lua.eval("ACCEPTED_GROUPS")) == 1,
      "Portaxi Host must reply HOPOK|1|rider:h77 and auto-accept Ridermage's party invite!")

# 5C. PortalTaxi (PTAXI: DUTY^1 & DUTY^0)
lua.execute("""
FireEvent("CHAT_MSG_ADDON", "PTAXI", "DUTY^1^1.2^Undercity - Trade Quarter^15000^4^9^Horde", "CHANNEL", "Undertaxi")
""")
check(lua.eval('ForeverPort.liveHosts["portal:undertaxi"] and ForeverPort.liveHosts["portal:undertaxi"].source == "PTAXI" and ForeverPort.liveHosts["portal:undertaxi"].runeCount == 9'),
      "PTAXI DUTY^1 must create Portal Seller entry with source='PTAXI' and runeCount=9")
lua.execute('FireEvent("CHAT_MSG_ADDON", "PTAXI", "DUTY^0^1.2^Undercity^0^0^0^Horde", "CHANNEL", "Undertaxi")')
check(lua.eval('ForeverPort.liveHosts["portal:undertaxi"]') is None, "PTAXI DUTY^0 must remove off-duty Portal Seller")

# 5D. Liminal Passage (LIMPASS: Q~ -> P~, inbound P~, R~ -> A~lead -> I~ -> auto-accept + T~)
lua.execute("""
SENT_ADDON = {}
FireEvent("CHAT_MSG_ADDON", "LIMPASS", "Q~ab12cd~1411~razor", "CHANNEL", "Limseeker")
FlushTimers(2.0)
""")
check(bool(lua.eval("""
(function()
    for _, m in ipairs(SENT_ADDON) do
        if m.prefix == "LIMPASS" and m.dist == "WHISPER" and m.target == "Limseeker" and string.sub(m.payload, 1, 9) == "P~ab12cd~" then
            return true
        end
    end
    return false
end)()
""")), "Hosting player must answer LIMPASS Q~ab12cd~1411~razor with jittered P~ab12cd~ presence whisper!")

lua.execute("""
ForeverPort:StopHosting(true)
FireEvent("CHAT_MSG_ADDON", "LIMPASS", "P~ff0011~online~2482~0.5120~0.3980~DRUID~60~Mount Hyjal~Summit of Eternity", "WHISPER", "Hyjaldruid")
""")
check(lua.eval('ForeverPort.liveHosts["hyjaldruid"] and ForeverPort.liveHosts["hyjaldruid"].source == "LIMPASS" and ForeverPort.liveHosts["hyjaldruid"].innID == "hyj_summit"'),
      "LIMPASS P~ presence whisper must map Summit of Eternity (2482) into hyj_summit!")

lua.execute("""
SENT_ADDON = {}
ACCEPTED_GROUPS = 0
ForeverPort:RequestPort(ForeverPort.liveHosts["hyjaldruid"])
local rid = ForeverPort.activeHop.limpassRid
-- Simulate group-leading LIMPASS host answering A~<rid>~lead -> ForeverPort replies I~<rid> & auto-accepts leader invite!
FireEvent("CHAT_MSG_ADDON", "LIMPASS", "A~" .. rid .. "~lead", "WHISPER", "Hyjaldruid")
FireEvent("PARTY_INVITE_REQUEST", "Hyjaldruid")
""")
check(bool(lua.eval("""
(function()
    for _, m in ipairs(SENT_ADDON) do
        if m.prefix == "LIMPASS" and string.sub(m.payload, 1, 2) == "I~" then return true end
    end
    return false
end)()
""")) and int(lua.eval("ACCEPTED_GROUPS")) == 1,
      "LIMPASS A~<rid>~lead must send I~<rid> and auto-accept the group leader's invite!")

print("[PASS 4] MageLink (0-slot), Portaxi (PTX), PortalTaxi (PTAXI) & Liminal Passage (LIMPASS) bridges verified")

# ============================================================================
# 6. ERR-113 Fixes: @partyN Cast Scroll Macro, CONFIRM_SUMMON Cleanup & Cozy Sleeping Bag Rejection
# ============================================================================
# 6A. Pre-party (/targetexact) vs Grouped (@party2) Secure Macro (<= 255B) + Cast 434752 + CONFIRM_SUMMON
lua.execute("""
STATE.inCombat = false
STATE.inGroup = false
STATE.partyUnits = {}
ForeverPort.liveHosts["sarrid backwood"] = {
    name = "Sarrid Backwood", baseName = "Sarrid", secondName = "Backwood",
    fullName = "Sarrid Backwood", wireName = "Sarrid Backwood",
    innID = "z_valanaar", innName = "Valanaar (Zephras Isle)",
    role = "FRIEND", feeMode = "FREE", feeCopper = 0, classFile = "HUNTER",
    source = "FP", isSelf = false, lastSeen = GetTime(),
}
ForeverPort:RequestPort(ForeverPort.liveHosts["sarrid backwood"])
ForeverPort:ToggleMainUI("network")
""")
pre_macro = str(lua.eval('ForeverPortCastScrollBtn:GetAttribute("macrotext")'))
check(pre_macro == "/targetexact Sarrid Backwood\n/use [exists,nocombat] item:213548" and len(pre_macro) <= 255,
      f"Pre-group Cast Scroll macro must /targetexact full space name, got: {pre_macro!r}")

lua.execute("""
STATE.inGroup = true
STATE.groupCount = 3
STATE.partyUnits["party1"] = { first = "Random", second = "Tank" }
STATE.partyUnits["party2"] = { first = "Sarrid", second = "Backwood" }
FireEvent("GROUP_ROSTER_UPDATE")
LFGParentFrame:Show()
if ForeverPortLFGSideTab then ForeverPortLFGSideTab:Click("LeftButton") end
""")
party_macro = str(lua.eval('ForeverPortCastScrollBtn:GetAttribute("macrotext")'))
lfg_macro = str(lua.eval('ForeverPortLFGCastScrollBtn:GetAttribute("macrotext")'))
expected_macro = "/target party2\n/use [@party2,exists,nocombat] item:213548"
check(party_macro == expected_macro and lfg_macro == expected_macro and len(party_macro) <= 255,
      f"Grouped Cast Scroll macro must target @party2 (<=255B), got main={party_macro!r}, lfg={lfg_macro!r}")

# Cast Scroll (spellID 434752) -> Rogue CONFIRM_SUMMON ignored -> Real CONFIRM_SUMMON confirmed + ghost popup hidden -> LOADING_SCREEN_DISABLED completes!
lua.execute("""
CONFIRMED_SUMMONS = 0
HIDDEN_POPUPS = {}
FireEvent("UNIT_SPELLCAST_SUCCEEDED", "player", "Cast-3-16001-434752", 434752)
assert((ForeverPort.activeHop.scrollCastAt or 0) > 0, "UNIT_SPELLCAST_SUCCEEDED 434752 must stamp scrollCastAt!")

-- Rogue warlock summoner must NOT be auto-confirmed!
STATE.summoner = "Random Warlock"
FireEvent("CONFIRM_SUMMON")
assert(CONFIRMED_SUMMONS == 0, "CONFIRM_SUMMON from non-host summoner MUST NOT be auto-confirmed!")

-- Active hop host summoner -> ConfirmSummon() + StaticPopup_Hide("CONFIRM_SUMMON")!
STATE.summoner = "Sarrid Backwood"
FireEvent("CONFIRM_SUMMON")
""")
check(int(lua.eval("CONFIRMED_SUMMONS")) == 1, "CONFIRM_SUMMON from active hop host must call C_SummonInfo.ConfirmSummon()")
check(bool(lua.eval("""
(function()
    for _, p in ipairs(HIDDEN_POPUPS) do if p == "CONFIRM_SUMMON" then return true end end
    return false
end)()
""")), "ERR-113: Must call StaticPopup_Hide('CONFIRM_SUMMON') so blank ghost summon popup never lingers!")

lua.execute("""
STATE.mapID = 2521
STATE.zone = "Zephras Isle"
STATE.subzone = "Valanaar"
FireEvent("LOADING_SCREEN_DISABLED")
""")
check(bool(lua.eval("ForeverPort.activeHop.completed == true")),
      "LOADING_SCREEN_DISABLED after Scroll summon must complete activeHop cleanly!")

# 6B. Cozy Sleeping Bag (1331671 "Resting" & 429960) Outdoor Rejection vs Camp Benefits (1229741) & Horde/Alliance Parity!
lua.execute("""
-- 1. Outdoor Durotar (1411, single-inn zone!) with Cozy Sleeping Bag 1331671 ("Resting") -> MUST REJECT!
STATE.faction = "Horde"
STATE.isResting = true
STATE.mapID = 1411
STATE.zone = "Durotar"
STATE.subzone = "Southfury Watershed"
STATE.aurasBySpell = { [1331671] = { spellId = 1331671, name = "Resting" } }
local inn1, why1 = ForeverPortInns:DetectCurrentOfficialInn()
assert(inn1 == nil and why1 == "CAMP_REST", "Outdoor Durotar Cozy Sleeping Bag (1331671) MUST be rejected as CAMP_REST, got " .. tostring(why1))

-- 2. Alliance Parity: Outdoor Elwynn Forest (1429, single-inn zone!) with Cozy Sleeping Bag 429960 -> MUST REJECT!
STATE.faction = "Alliance"
STATE.mapID = 1429
STATE.zone = "Elwynn Forest"
STATE.subzone = "Crystal Lake"
STATE.aurasBySpell = { [429960] = { spellId = 429960, name = "Cozy Sleeping Bag" } }
local inn2, why2 = ForeverPortInns:DetectCurrentOfficialInn()
assert(inn2 == nil and why2 == "CAMP_REST", "Outdoor Elwynn Cozy Sleeping Bag (429960) MUST be rejected as CAMP_REST, got " .. tostring(why2))

-- 3. Alliance Real Inn (Goldshire / Lion's Pride Inn) with 1229741 ("Camp Benefits" XP buff) -> MUST SUCCEED!
STATE.subzone = "Lion's Pride Inn"
STATE.aurasBySpell = { [1229741] = { spellId = 1229741, name = "Camp Benefits" } }
local inn3, why3 = ForeverPortInns:DetectCurrentOfficialInn()
assert(inn3 ~= nil and inn3.id == "ek_goldshire", "Camp Benefits (1229741) inside Lion's Pride Inn MUST NOT block hosting, got " .. tostring(why3))

-- 4. Major Capitals (Stormwind 1453 & Orgrimmar 1454) with 1331671 -> MUST SUCCEED!
STATE.mapID = 1453
STATE.zone = "Stormwind City"
STATE.subzone = "Trade District"
STATE.aurasBySpell = { [1331671] = { spellId = 1331671, name = "Resting" } }
local inn4 = ForeverPortInns:DetectCurrentOfficialInn()
assert(inn4 ~= nil and inn4.id == "sw_city", "Stormwind Capital (1453) must remain valid even with Sleeping Bag buff!")

STATE.faction = "Horde"
STATE.mapID = 1454
STATE.zone = "Orgrimmar"
STATE.subzone = "Valley of Strength"
local inn5 = ForeverPortInns:DetectCurrentOfficialInn()
assert(inn5 ~= nil and inn5.id == "org_city", "Orgrimmar Capital (1454) must remain valid even with Sleeping Bag buff!")

-- 5. Neutral Powderfuse Port (2548) valid for BOTH Horde and Alliance without Sleeping Bag:
STATE.aurasBySpell = {}
STATE.mapID = 2548
STATE.zone = "The Riverglades"
STATE.subzone = "Powderfuse Port"
for _, fac in ipairs({ "Horde", "Alliance" }) do
    STATE.faction = fac
    local innP = ForeverPortInns:DetectCurrentOfficialInn()
    assert(innP ~= nil and innP.id == "rg_powderfuse", "Powderfuse Port (2548) must match for " .. fac)
end
""")
print("[PASS 5] ERR-113 @partyN Cast Scroll macro, CONFIRM_SUMMON ghost-popup cleanup & Cozy Sleeping Bag Horde/Alliance checks verified")

# ============================================================================
# 7. Slash Commands (/fp status, /fp bridges), Dual Themes, 2D Non-Overlap & Button-Fit Audit
# ============================================================================
lua.execute("""
SlashCmdList["FOREVERPORT"]("status")
SlashCmdList["FOREVERPORT"]("bridges")
SlashCmdList["FOREVERPORT"]("bridges portaxi")
SlashCmdList["FOREVERPORT"]("bridges portaxi")
SlashCmdList["FOREVERPORT"]("bridges sync")
""")
check(lua.eval("ForeverPort:GetSettings().portaxiInterop") is True, "/fp bridges portaxi toggle round-trip must restore True")

for theme in ("navy", "wow"):
    lua.execute(f"""
    ForeverPort:GetSettings().theme = "{theme}"
    ForeverPort:NotifyUI("THEME_UPDATED")
    ForeverPort:ToggleMainUI("network")
    """)
    for tab_name in ("network", "oncall", "host"):
        lua.execute(f'ForeverPort:ToggleMainUI("{tab_name}")')
        ov = [v for v in lua.eval("ResolveFrameRects(ForeverPortMainFrame)").values()]
        check(len(ov) == 0, f"2D Overlap in ForeverPortMainFrame ({theme} / '{tab_name}'): {ov}")

    # Walkthrough Steps 1..5 (including Step 3 GetKnownPortalMask!)
    for step in range(1, 6):
        lua.execute(f"ForeverPort:ShowGuide({step})")
        ov_g = [v for v in lua.eval("ResolveFrameRects(ForeverPortWalkthroughFrame)").values()]
        check(len(ov_g) == 0, f"2D Overlap in ForeverPortWalkthroughFrame Step {step} ({theme}): {ov_g}")

    # Stats Window & LFG Embed
    lua.execute('SlashCmdList["FOREVERPORT"]("stats")')
    ov_s = [v for v in lua.eval("ResolveFrameRects(ForeverPortStatsFrame)").values()]
    check(len(ov_s) == 0, f"2D Overlap in ForeverPortStatsFrame ({theme}): {ov_s}")
    ov_lfg = [v for v in lua.eval("ResolveFrameRects(ForeverPortLFGEmbedPanel)").values()]
    check(len(ov_lfg) == 0, f"2D Overlap in ForeverPortLFGEmbedPanel ({theme}): {ov_lfg}")

    btns = lua.eval("""
    (function()
        local out = {}
        local function walk(n)
            if not n or not n._shown then return end
            if n._type == "Button" and tostring(n._text or "") ~= "" then
                out[#out + 1] = { name = tostring(n._name or ""), text = tostring(n._text), width = tonumber(n._width) or 0 }
            end
            for _, c in ipairs(n._children or {}) do walk(c) end
        end
        walk(ForeverPortMainFrame)
        walk(ForeverPortWalkthroughFrame)
        walk(ForeverPortStatsFrame)
        walk(ForeverPortLFGEmbedPanel)
        return out
    end)()
    """)
    for b in btns.values():
        plain = strip_wow_colors(str(b["text"]))
        w = float(b["width"])
        if w >= 24:
            check(len(plain) * 6.8 + 10.0 <= w + 1e-6,
                  f"Button text overflow ({theme}, {b['name']}): '{plain}' ({len(plain)} chars) > {w}px")

print("[PASS 6] /fp status + /fp bridges, Dual Themes (navy & wow), 5-Step Guide, Stats, LFG Embed, 0 2D overlaps & button-fit verified")
print(f"\nALL {PASS_COUNT}/{PASS_COUNT} FU-127 + ERR-113 FOREVERPORT v1.2.0 ASSERTIONS PASSED 100% GREEN!")
