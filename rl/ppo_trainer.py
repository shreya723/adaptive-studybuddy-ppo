# rl/ppo_trainer.py

import torch
import torch.nn as nn
import torch.optim as optim
from rl.ppo_dataset import load_synthetic_data
from rl.ppo_config import PPO_CONFIG
from rl.ppo_model import PPOModel


def train_ppo():
    states, actions, rewards = load_synthetic_data()

    model = PPOModel(
        PPO_CONFIG["state_dim"],
        PPO_CONFIG["action_dim"],
        PPO_CONFIG["hidden_dim"]
    )

    optimizer = optim.Adam(model.parameters(), lr=PPO_CONFIG["lr"])

    for epoch in range(PPO_CONFIG["epochs"]):
        logits, values = model(states)

        dist = torch.distributions.Categorical(logits=logits)
        log_probs = dist.log_prob(actions)

        advantages = rewards - values.squeeze().detach()

        ratio = torch.exp(log_probs - log_probs.detach())
        clipped = torch.clamp(
            ratio,
            1 - PPO_CONFIG["clip_eps"],
            1 + PPO_CONFIG["clip_eps"]
        )

        policy_loss = -torch.mean(
            torch.min(ratio * advantages, clipped * advantages)
        )

        value_loss = nn.MSELoss()(values.squeeze(), rewards)
        entropy = dist.entropy().mean()

        loss = (
            policy_loss
            + PPO_CONFIG["value_coef"] * value_loss
            - PPO_CONFIG["entropy_coef"] * entropy
        )

        optimizer.zero_grad()
        loss.backward()
        nn.utils.clip_grad_norm_(model.parameters(), PPO_CONFIG["max_grad_norm"])
        optimizer.step()

        print(
            f"Epoch {epoch+1} | "
            f"Policy: {policy_loss.item():.4f} | "
            f"Value: {value_loss.item():.4f} | "
            f"Entropy: {entropy.item():.4f}"
        )

    #torch.save(model.state_dict(), "trained_ppo.pt")
    torch.save(
    {
        "policy": model.actor.state_dict(),
        "value": model.critic.state_dict()
    },
    "trained_ppo.pt"
)


    print("✅ PPO model saved as trained_ppo.pt")


if __name__ == "__main__":
    train_ppo()
