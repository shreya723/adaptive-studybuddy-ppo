# rl/ppo_config.py

PPO_CONFIG = {
    "state_dim": 5,
    "action_dim": 3,
    "hidden_dim": 128,

    "lr": 3e-4,
    "gamma": 0.99,
    "gae_lambda": 0.95,
    "clip_eps": 0.2,

    "epochs": 10,
    "batch_size": 64,

    "entropy_coef": 0.01,
    "value_coef": 0.5,

    "max_grad_norm": 0.5
}
