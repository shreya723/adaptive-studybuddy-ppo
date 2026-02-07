import random

class SyntheticLearner:
    def __init__(self):
        self.learning_level = "Beginner"
        self.stress_score = 0
        self.interaction_count = 0

    def step(self):
        self.interaction_count += 1

        # Simulate learning progression
        if self.interaction_count > 15 and random.random() < 0.3:
            self.learning_level = "Intermediate"
        if self.interaction_count > 30 and random.random() < 0.2:
            self.learning_level = "Advanced"

        # Simulate stress fluctuation
        if random.random() < 0.1:
            self.stress_score = min(3, self.stress_score + 1)
        else:
            self.stress_score = max(0, self.stress_score - 1)

        return {
            "learning_level": self.learning_level,
            "stress_score": self.stress_score,
            "interaction_count": self.interaction_count
        }
