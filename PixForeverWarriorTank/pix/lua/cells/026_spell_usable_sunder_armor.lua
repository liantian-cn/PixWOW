-- 破甲攻击：最高已学等级当前可用时为白色。
local addonName, addonTable = ...

-- 项目引用
local RegisterSpellUsableCell = addonTable.RegisterSpellUsableCell

-- 本地配置
local X = 26
local SPELL_IDS = { 11597, 11596, 8380, 7405, 7386 }

RegisterSpellUsableCell(X, SPELL_IDS)
