# rl/controller.py

from rl.state_builder import build_state
from rl.reward_engine import compute_reward
from rl.ppo_agent import PPOAgent
from rl.adapter import apply_policy
from evaluation.logger import log_step

MIN_INTERACTIONS_FOR_RL = 5


class RLController:
    def __init__(self, enabled=True):
        self.agent = PPOAgent()
        self.prev_state = None
        self.enabled = enabled

    def step(self, session_state):
        current_state = build_state(session_state)

        # 🔹 Detect synthetic vs real session
        is_synthetic = getattr(session_state, "is_synthetic", False)
        log_mode = "synthetic" if is_synthetic else "rl"

        # 🔴 BASELINE MODE (RL OFF)
        if not self.enabled:
            log_step(
                state=current_state,
                action=None,
                reward=None,
                mode="baseline",
                note="RL disabled"
            )
            self.prev_state = current_state
            return

        # 🟡 WARM-UP PHASE (NO POLICY / NO REWARD)
        if session_state.interaction_count < MIN_INTERACTIONS_FOR_RL:
            log_step(
                state=current_state,
                action=None,
                reward=None,
                mode=log_mode,
                note="Warm-up phase"
            )
            self.prev_state = current_state
            return

        # 🟢 RL ACTIVE
        action_bundle = self.agent.select_action(current_state)
        action = action_bundle["action"]

        apply_policy(action, session_state)

        reward = (
            compute_reward(self.prev_state, current_state)
            if self.prev_state else None
        )

        log_step(
            state=current_state,
            action=action,
            reward=reward,
            mode=log_mode
        )

        self.prev_state = current_state

