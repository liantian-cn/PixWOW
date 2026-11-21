-- 雷霆一击：最高已学等级当前可用时为白色。
local addonName, addonTable = ...

-- 项目引用
local RegisterSpellUsableCell = addonTable.RegisterSpellUsableCell

-- 本地配置
local X = 54
local SPELL_IDS = { 11581, 11580, 8205, 8204, 8198, 6343 }

RegisterSpellUsableCell(X, SPELL_IDS)
