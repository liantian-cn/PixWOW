-- 英勇打击：最高已学等级当前可用时为白色。
local addonName, addonTable = ...

-- 项目引用
local RegisterSpellUsableCell = addonTable.RegisterSpellUsableCell

-- 本地配置
local X = 51
local SPELL_IDS = { 25286, 11567, 11566, 11565, 11564, 1608, 285, 284, 78 }

RegisterSpellUsableCell(X, SPELL_IDS)
