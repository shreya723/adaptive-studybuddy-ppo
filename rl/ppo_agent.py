# rl/ppo_agent.py

import torch
from torch.distributions import Categorical
from rl.networks import PolicyNetwork, ValueNetwork
from rl.encoder import encode_state
from rl.action_space import ACTION_SPACE
from rl.ppo_config import PPO_CONFIG


class PPOAgent:
    """
    Phase-6 PPO Agent
    - Training-compatible
    - Inference-ready
    """

    def __init__(self, load_trained=True):
        self.policy = PolicyNetwork(
            PPO_CONFIG["state_dim"],
            len(ACTION_SPACE)
        )
        self.value = ValueNetwork(PPO_CONFIG["state_dim"])

        if load_trained:
            self._load_model()

    def _load_model(self):
        try:
            checkpoint = torch.load("trained_ppo.pt", map_location="cpu")
            self.policy.load_state_dict(checkpoint["policy"])
            self.value.load_state_dict(checkpoint["value"])
            print("✅ Trained PPO model loaded")
        except Exception:
            print("⚠ PPO model not found, using untrained weights")

    def forward(self, states):
        logits = self.policy(states)
        values = self.value(states)
        return logits, values

    def select_action(self, state):
        with torch.no_grad():
            state_vec = torch.tensor(
                encode_state(state),
                dtype=torch.float32
            )

            probs = self.policy(state_vec)
            dist = Categorical(probs)

            action_idx = dist.sample()

            return {
                "action": ACTION_SPACE[action_idx.item()],
                "log_prob": float(dist.log_prob(action_idx).item()),
                "value": float(self.value(state_vec).item())
            }

    def parameters(self):
        return list(self.policy.parameters()) + list(self.value.parameters())

    def state_dict(self):
        return {
            "policy": self.policy.state_dict(),
            "value": self.value.state_dict()
        }
