# **Adaptive Study Buddy**

Adaptive StudyBuddy is a research-oriented intelligent tutoring system that combines rule-based personalization, reinforcement learning (PPO), and learner modeling to dynamically adapt content difficulty, summaries, and learning flow based on user behavior and stress signals.
This project is implemented as a Streamlit-based interactive system and evaluated using controlled synthetic learners for academic-safe reinforcement learning experimentation.


# **Key Features**

1)Personalized Learning Interface:
- Adaptive summaries (short / medium / detailed)
- Dynamic quiz difficulty adjustment
- Learner level modeling (Beginner → Intermediate → Advanced)

2)Learner Modeling:
- Interaction frequency
- Stress indicators
- Performance proxy scores

3)Reinforcement Learning:
- Phase-5: Rule-based + PPO inference (no training)
- Phase-6: Offline PPO training using synthetic learners
- Safe deployment without online exploration

4)Academic Evaluation Framework:
- Baseline vs PPO comparison
- Synthetic learner simulations
- Statistical significance testing
- Reward, stress, confidence, and composite metrics

Other Features:
- PDF upload (PyPDF2 extraction)
- Real-time chat interface
- Deployed on Streamlit Cloud


## **Project Structure**

```
AI_StudyBuddy/
│
├── main.py                     # Streamlit entry point
│
├── rl/                          # Reinforcement Learning Core
│   ├── controller.py            # RL orchestration logic
│   ├── ppo_agent.py             # PPO inference agent
│   ├── ppo_model.py             # PPO actor-critic model
│   ├── ppo_trainer.py           # Offline PPO trainer
│   ├── ppo_dataset.py           # Dataset loader (synthetic logs)
│   ├── ppo_config.py            # PPO hyperparameters
│   ├── encoder.py               # State encoding
│   ├── reward_engine.py         # Reward formulation
│
├── simulation/                  # Synthetic Learner Environment
│   ├── synthetic_learner.py
│   ├── session_simulator.py
│   └── generate_rl_data.py
│
├── evaluation/                  # Experimental Evaluation
│   ├── compute_metrics.py
│   ├── statistical_test.py
│   ├── plot_rewards.py
│   ├── plot_stress.py
│   ├── plot_confidence.py
│   └── logs/
│
├── trained_ppo.pt               # Trained PPO model (Phase-6)
│
├── .env.example                 # Environment variable template
├── .gitignore
└── README.md

```

## **API Configuration**

This project uses environment variables for all API keys.
Create a .env file in the project root:
```
GEMINI_API_KEY=your_gemini_key_here
```
The .env file is intentionally excluded from version control.

## **Getting Started**

### Create virtual environment
```
python -m venv .venv
.venv\Scripts\activate
```
### Install dependencies
```
pip install -r requirements.txt
```
### Launch StudyBuddy
```
streamlit run main.py
```

## **Experimental Phases**

###Phase-5: Baseline vs RL (Inference-Only):
- Rule-based adaptation
- PPO used only for action selection
- No training or policy updates
- Logs collected from real and synthetic sessions

###Phase-6: Offline PPO Training:
- Synthetic learners generate trajectories
- PPO trained offline
- No online exploration (academic-safe)
- Trained model reused for inference

## **Evaluation Metrics**

| Metric           | Description                      |
| ---------------- | -------------------------------- |
| Reward Curve     | Learning effectiveness over time |
| Stress Curve     | Learner cognitive stability      |
| Confidence Curve | Policy consistency               |
| Composite Score  | Weighted performance metric      |
| Statistical Test | Welch’s t-test (Baseline vs PPO) |

## **Running Evaluations**

###Phase-5 vs Phase-6 Metrics
```
python -m evaluation.compute_metrics
python -m evaluation.statistical_test
```

###Generate Plots
```
python -m evaluation.plot_rewards
python -m evaluation.plot_stress
python -m evaluation.plot_confidence
```

###Plots are saved to:
```
evaluation/figures/
```

## **Why Synthetic Learners?**
- Ethical & academic-safe RL experimentation
- Large-scale training data generation
- No real learner risk
- Controlled stress and learning trajectories

## **Research Contribution**
This project demonstrates:
- Safe application of PPO in education
- Offline RL for adaptive learning systems
- Transparent evaluation without online policy drift
- Practical hybridization of rule-based + RL systems


---

---
