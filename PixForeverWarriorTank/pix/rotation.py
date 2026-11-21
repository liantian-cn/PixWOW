"""Forever 防战：每轮只执行首个命中的动作。"""
from pix.action import Cast, Idle
from pix.context import Context


class Rotation:
    def __init__(self) -> None:
        self.keymap: dict[str, str] = {
            "英勇打击": "RCTRL-NUMPAD1",
            "撕裂": "RCTRL-NUMPAD2",
            "破甲英勇打击": "RSHIFT-NUMPAD4",
            "雷霆顺劈斩": "RSHIFT-NUMPAD5",
            "乘胜追击": "RSHIFT-NUMPAD3",
            "复仇": "RCTRL-NUMPAD3",
            "挫志怒吼": "RCTRL-NUMPAD4",
            "战斗怒吼": "RCTRL-NUMPAD5",
            "破甲攻击": "RCTRL-NUMPAD6",
            "防御姿态": "RCTRL-NUMPAD7",
            "盾牌格挡": "RCTRL-NUMPAD8",
            "焦点盾击": "RCTRL-NUMPAD9",
            "目标盾击": "RCTRL-NUMPAD0",
            "雷霆一击": "RSHIFT-NUMPAD1",
            "顺劈斩": "RSHIFT-NUMPAD2",
        }

    def check_pause(self, ctx: Context) -> Idle | None:
        # 如果 插件未启用
        # => 不执行动作
        if not ctx.enable:
            return Idle("插件未启用")
        # 如果 插件延迟中
        # => 不执行动作
        if ctx.delaying:
            return Idle("插件延迟中")
        # 如果 玩家不在战斗
        # => 不执行动作
        if not ctx.player_in_combat:
            return Idle("玩家不在战斗")
        # 如果 玩家正在施法或引导
        # => 不执行动作
        if ctx.player_cast_progress > 0:
            return Idle("玩家正在施法或引导")
        # 如果 玩家正在蓄力
        # => 不执行动作
        if ctx.player_is_empowering:
            return Idle("玩家正在蓄力")
        # 如果 目标不可攻击
        # => 不执行动作
        if not (ctx.target_is_exists and ctx.target_is_alive and ctx.target_can_attack):
            return Idle("目标不可攻击")
        # 如果 玩家的目标是玩家
        # => 不执行动作
        if ctx.player_is_player_target:
            return Idle("玩家的目标是玩家")
        # 如果 玩家未存活
        # => 不执行动作
        if not ctx.player_is_alive:
            return Idle("玩家未存活")
        # 如果 坐骑、载具、输入或地面选点中
        # => 不执行动作
        if ctx.player_in_vehicle or ctx.player_is_chatting or ctx.player_is_targeting_spell:
            return Idle("坐骑、载具、输入或地面选点中")
        return None

    def interrupt_rotation(self, ctx: Context, rage: float) -> Cast | None:
        # 如果 盾击冷却不为0或怒气不严格大于10
        # => 跳过打断
        if ctx.spell_cd_shield_bash != 0 or rage <= 10:
            return None
        # 如果 焦点存在、存活、可攻击且不可协助，在近战范围，施法可打断且不在黑名单，已过进度严格超过配置阈值
        # => 优先对焦点盾击
        if (ctx.focus_is_exists and ctx.focus_is_alive and ctx.focus_can_attack
                and not ctx.focus_can_assist and ctx.focus_in_melee_range
                and ctx.focus_cast_interruptible
                and ctx.focus_cast_progress > ctx.interrupt_progress_threshold):
            return Cast("焦点盾击")
        # 如果 目标打断开启，当前目标在近战范围、施法可打断且不在黑名单，已过进度严格超过阈值
        # => 对通过全局有效性门控的当前目标盾击
        if (ctx.target_interrupt_enabled and ctx.target_in_melee_range
                and ctx.target_cast_interruptible
                and ctx.target_cast_progress > ctx.interrupt_progress_threshold):
            return Cast("目标盾击")
        return None

    def main_rotation(self, ctx: Context) -> Cast | Idle:
        action = self.check_pause(ctx)
        # 如果 暂停检查返回动作
        # => 本轮结束
        if action is not None:
            return action
        rage = ctx.power_rage_ratio * ctx.power_rage_max
        interrupt = self.interrupt_rotation(ctx, rage)
        # 如果 打断命中
        # => 本轮只执行盾击
        if interrupt is not None:
            return interrupt
        # 如果 当前不是防御姿态18
        # => 切换防御姿态，本轮结束
        if ctx.player_stance != 18:
            return Cast("防御姿态")
        # 如果 强制AOE，或自动模式且可观察近战敌人数严格大于2
        # => 执行AOE；仅单体及其他情况执行单体
        aoe = ctx.attack_mode == 20 or (ctx.attack_mode == 0 and ctx.player_enemies_count > 2)
        # 如果练级模式开启
        # => 执行独立练级循环
        if ctx.leveling_enabled:
            result = self.leveling_rotation(ctx, rage, aoe)
        # 如果选择普通 AOE
        # => 执行 AOE 循环
        elif aoe:
            result = self.aoe_rotation(ctx, rage)
        # 如果选择普通单体
        # => 执行单体循环
        else:
            result = self.single_target_rotation(ctx, rage)
        # 如果 输出分支命中
        # => 执行该动作，否则等待
        if result is not None:
            return result
        return Idle("无满足条件的技能")

    def single_target_rotation(self, ctx: Context, rage: float) -> Cast | None:
        # 如果目标在近战范围、盾牌格挡可用且冷却结束，自身无格挡
        # => 施放盾牌格挡
        if ctx.target_in_melee_range and ctx.spell_usable_shield_block and ctx.spell_cd_shield_block == 0 and not ctx.player_has_buff_shield_block:
            return Cast("盾牌格挡")
        # 如果目标在近战范围、乘胜追击可用且冷却结束
        # => 施放乘胜追击
        if ctx.target_in_melee_range and ctx.spell_usable_victory_rush and ctx.spell_cd_victory_rush == 0:
            return Cast("乘胜追击")
        # 如果目标在近战范围、复仇可用且冷却结束
        # => 施放复仇
        if ctx.target_in_melee_range and ctx.spell_usable_revenge and ctx.spell_cd_revenge == 0:
            return Cast("复仇")
        # 如果目标在近战范围且破甲可用，层数 <= 2 或剩余 ≤5 秒
        # => 施放破甲攻击
        if (ctx.target_in_melee_range and ctx.spell_usable_sunder_armor
                and (ctx.target_sunder_armor_stacks <= 2 or ctx.target_sunder_armor_remaining <= 5)):
            return Cast("破甲攻击")
        # 如果目标在近战范围、雷霆剩余 ≤1 秒且技能可用
        # => 施放雷霆一击
        if ctx.target_in_melee_range and ctx.target_thunder_clap_remaining <= 1 and ctx.spell_usable_thunder_clap:
            return Cast("雷霆一击")
        # 如果自身战斗怒吼剩余 ≤5 秒且技能可用
        # => 施放战斗怒吼
        if ctx.player_battle_shout_remaining <= 5 and ctx.spell_usable_battle_shout:
            return Cast("战斗怒吼")
        # 如果目标在近战范围、挫志剩余 ≤1 秒且技能可用
        # => 施放挫志怒吼
        if ctx.target_in_melee_range and ctx.target_demoralizing_shout_remaining <= 1 and ctx.spell_usable_demoralizing_shout:
            return Cast("挫志怒吼")
        # 如果目标在近战范围且破甲可用，层数 < 5 或剩余 ≤5 秒
        # => 施放破甲攻击
        if (ctx.target_in_melee_range and ctx.spell_usable_sunder_armor
                and (ctx.target_sunder_armor_stacks < 5 or ctx.target_sunder_armor_remaining <= 5)):
            return Cast("破甲攻击")
        # 如果撕裂已开启且可用，目标在近战范围、类型允许且自身撕裂剩余 ≤1 秒
        # => 施放撕裂
        if (ctx.target_in_melee_range and ctx.rend_enabled and ctx.spell_usable_rend
                and ctx.target_creature_type not in (0, 4, 6, 9) and ctx.target_rend_remaining <= 1):
            return Cast("撕裂")
        # 近战泄怒：两技能均可用时优先组合，否则尝试高怒气雷霆。
        # 如果目标在近战范围
        # => 检查泄怒条件
        if ctx.target_in_melee_range:
            # 如果英勇与破甲均可用
            # => 按怒气选择组合宏或英勇
            if ctx.spell_usable_heroic_strike and ctx.spell_usable_sunder_armor:
                # 如果怒气达到 60
                # => 进入高怒气分支
                if rage >= 60:
                    return Cast("破甲英勇打击")
                # 如果怒气达到 40
                # => 施放英勇
                if rage >= 40:
                    return Cast("英勇打击")
            # 如果英勇或破甲不可用、怒气达到 60 且雷霆可用
            # => 施放雷霆
            elif rage >= 60 and ctx.spell_usable_thunder_clap:
                return Cast("雷霆一击")
        return None

    def aoe_rotation(self, ctx: Context, rage: float) -> Cast | None:
        # 如果目标在近战范围、雷霆剩余 ≤1 秒且技能可用
        # => 施放雷霆一击
        if ctx.target_in_melee_range and ctx.target_thunder_clap_remaining <= 1 and ctx.spell_usable_thunder_clap:
            return Cast("雷霆一击")
        # 如果目标在近战范围、盾牌格挡可用且冷却结束，自身无格挡
        # => 施放盾牌格挡
        if ctx.target_in_melee_range and ctx.spell_usable_shield_block and ctx.spell_cd_shield_block == 0 and not ctx.player_has_buff_shield_block:
            return Cast("盾牌格挡")
        # 如果目标在近战范围、乘胜追击可用且冷却结束
        # => 施放乘胜追击
        if ctx.target_in_melee_range and ctx.spell_usable_victory_rush and ctx.spell_cd_victory_rush == 0:
            return Cast("乘胜追击")
        # 如果目标在近战范围、复仇可用且冷却结束
        # => 施放复仇
        if ctx.target_in_melee_range and ctx.spell_usable_revenge and ctx.spell_cd_revenge == 0:
            return Cast("复仇")
        # 如果自身战斗怒吼剩余 ≤5 秒且技能可用
        # => 施放战斗怒吼
        if ctx.player_battle_shout_remaining <= 5 and ctx.spell_usable_battle_shout:
            return Cast("战斗怒吼")
        # 如果目标在近战范围、挫志剩余 ≤1 秒且技能可用
        # => 施放挫志怒吼
        if ctx.target_in_melee_range and ctx.target_demoralizing_shout_remaining <= 1 and ctx.spell_usable_demoralizing_shout:
            return Cast("挫志怒吼")
        # 如果目标在近战范围且破甲可用，层数 <= 2 或剩余 ≤5 秒
        # => 施放破甲攻击
        if (ctx.target_in_melee_range and ctx.spell_usable_sunder_armor
                and (ctx.target_sunder_armor_stacks <= 2 or ctx.target_sunder_armor_remaining <= 5)):
            return Cast("破甲攻击")
        # 如果目标在近战范围且破甲可用，层数 < 5 或剩余 ≤5 秒
        # => 施放破甲攻击
        if (ctx.target_in_melee_range and ctx.spell_usable_sunder_armor
                and (ctx.target_sunder_armor_stacks < 5 or ctx.target_sunder_armor_remaining <= 5)):
            return Cast("破甲攻击")
        # 如果撕裂已开启且可用，目标在近战范围、类型允许且自身撕裂剩余 ≤1 秒
        # => 施放撕裂
        if (ctx.target_in_melee_range and ctx.rend_enabled and ctx.spell_usable_rend
                and ctx.target_creature_type not in (0, 4, 6, 9) and ctx.target_rend_remaining <= 1):
            return Cast("撕裂")
        # 近战泄怒：60 怒气优先组合；缺少雷霆时结束本轮。
        # 如果目标在近战范围
        # => 检查泄怒条件
        if ctx.target_in_melee_range:
            # 如果怒气达到 60
            # => 进入高怒气分支
            if rage >= 60:
                # 如果雷霆可用
                # => 按顺劈可用性选择组合宏或雷霆
                if ctx.spell_usable_thunder_clap:
                    # 如果顺劈可用
                    # => 使用雷霆顺劈宏
                    if ctx.spell_usable_cleave:
                        return Cast("雷霆顺劈斩")
                    return Cast("雷霆一击")
            # 如果怒气达到 45 且不足 60、顺劈可用
            # => 使用顺劈
            elif rage >= 45 and ctx.spell_usable_cleave:
                return Cast("顺劈斩")
        return None

    def leveling_rotation(self, ctx: Context, rage: float, aoe: bool) -> Cast | None:
        # 如果目标在近战范围、盾牌格挡可用且冷却结束，自身无格挡
        # => 施放盾牌格挡
        if ctx.target_in_melee_range and ctx.spell_usable_shield_block and ctx.spell_cd_shield_block == 0 and not ctx.player_has_buff_shield_block:
            return Cast("盾牌格挡")
        # 如果目标在近战范围、乘胜追击可用且冷却结束
        # => 施放乘胜追击
        if ctx.target_in_melee_range and ctx.spell_usable_victory_rush and ctx.spell_cd_victory_rush == 0:
            return Cast("乘胜追击")
        # 如果目标在近战范围、复仇可用且冷却结束
        # => 施放复仇
        if ctx.target_in_melee_range and ctx.spell_usable_revenge and ctx.spell_cd_revenge == 0:
            return Cast("复仇")
        # 如果自身战斗怒吼剩余 ≤5 秒且技能可用
        # => 施放战斗怒吼
        if ctx.player_battle_shout_remaining <= 5 and ctx.spell_usable_battle_shout:
            return Cast("战斗怒吼")
        # 如果撕裂已开启且可用，目标在近战范围、类型允许且没有自身撕裂
        # => 施放撕裂
        if (ctx.target_in_melee_range and ctx.rend_enabled and ctx.spell_usable_rend
                and ctx.target_creature_type not in (0, 4, 6, 9) and not ctx.target_has_debuff_rend):
            return Cast("撕裂")
        # 练级泄怒只按当前模式使用顺劈或英勇。
        # 如果目标在近战范围
        # => 检查泄怒条件
        if ctx.target_in_melee_range:
            # 如果练级 AOE、怒气达到 45 且顺劈可用
            # => 使用顺劈
            if aoe and rage >= 45 and ctx.spell_usable_cleave:
                return Cast("顺劈斩")
            # 如果练级单体、怒气达到 35 且英勇可用
            # => 使用英勇
            if not aoe and rage >= 35 and ctx.spell_usable_heroic_strike:
                return Cast("英勇打击")
        return None
