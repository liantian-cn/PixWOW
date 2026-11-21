-- 撕裂：最高已学等级当前可用时为白色。
local addonName, addonTable = ...

-- 项目引用
local RegisterSpellUsableCell = addonTable.RegisterSpellUsableCell

-- 本地配置
local X = 50
local SPELL_IDS = { 11574, 11573, 11572, 6548, 6547, 6546, 772 }

RegisterSpellUsableCell(X, SPELL_IDS)
