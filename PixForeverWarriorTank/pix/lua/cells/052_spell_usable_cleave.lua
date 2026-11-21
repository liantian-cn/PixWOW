-- 顺劈斩：最高已学等级当前可用时为白色。
local addonName, addonTable = ...

-- 项目引用
local RegisterSpellUsableCell = addonTable.RegisterSpellUsableCell

-- 本地配置
local X = 52
local SPELL_IDS = { 20569, 11609, 11608, 7369, 845 }

RegisterSpellUsableCell(X, SPELL_IDS)
