-- 盾牌格挡：最高已学等级当前可用时为白色。
local addonName, addonTable = ...

-- 项目引用
local RegisterSpellUsableCell = addonTable.RegisterSpellUsableCell

-- 本地配置
local X = 53
local SPELL_IDS = { 2565 }

RegisterSpellUsableCell(X, SPELL_IDS)
