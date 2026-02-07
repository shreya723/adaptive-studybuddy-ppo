from simulation.session_simulator import run_simulated_session

if __name__ == "__main__":
    print("Generating synthetic PPO data...")
    for i in range(5):  # 5 learners
        run_simulated_session(steps=120)
        print(f"✔ Learner {i+1} completed")
