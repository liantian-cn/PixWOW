-- 战斗怒吼：最高已学等级当前可用时为白色。
local addonName, addonTable = ...

-- 项目引用
local RegisterSpellUsableCell = addonTable.RegisterSpellUsableCell

-- 本地配置
local X = 55
local SPELL_IDS = { 25289, 11551, 11550, 11549, 6192, 5242, 6673 }

RegisterSpellUsableCell(X, SPELL_IDS)
