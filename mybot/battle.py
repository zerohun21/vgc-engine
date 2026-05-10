from typing import Optional
from vgc2.agent import BattlePolicy
from vgc2.battle_engine import State, BattleCommand, TeamView

class MyBattlePolicy(BattlePolicy):
    def decision(self, state: State,
                 opp_view: Optional[TeamView] = None) -> list[BattleCommand]:
        # state.sides[0].team.active   ← 내 액티브 포켓몬들
        # state.sides[1].team.active   ← 상대 액티브 포켓몬들
        # 각 액티브마다 (move_idx, target_idx) 튜플 반환
        # move_idx == -1 이면 교체, target_idx는 reserve 인덱스
        ...