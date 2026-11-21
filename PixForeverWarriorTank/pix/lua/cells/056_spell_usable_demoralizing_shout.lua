-- 挫志怒吼：最高已学等级当前可用时为白色。
local addonName, addonTable = ...

-- 项目引用
local RegisterSpellUsableCell = addonTable.RegisterSpellUsableCell

-- 本地配置
local X = 56
local SPELL_IDS = { 11556, 11555, 11554, 6190, 1160 }

RegisterSpellUsableCell(X, SPELL_IDS)
