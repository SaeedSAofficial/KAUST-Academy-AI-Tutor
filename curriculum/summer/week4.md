# Summer week 4: Reinforcement Learning I: foundations → PPO → DDPG

Markov decision processes, value-based and policy-based methods.

## Schedule and slides (newest official decks)

| Day | Topic | Decks |
|---|---|---|
| 1 | RL foundations: MDPs and Bellman equations | [01 RL Foundations](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Reinforcement_Learning/01_RL_Foundations.pdf) |
| 2 | Value-based: Q-learning, SARSA, DQN | [02 Value-Based Methods](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Reinforcement_Learning/02_Value-Based_Methods.pdf) |
| 3 | Policy gradient: REINFORCE, actor-critic | [03 Vanilla Policy Gradient](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Reinforcement_Learning/03_Vanilla_Policy_Gradient.pdf) |
| 4 | Policy optimization: A2C → TRPO → PPO | [04 Policy Optimization](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Reinforcement_Learning/04_Policy_Optimization.pdf) |
| 5 | Continuous control I: DPG, DDPG | [05 Continuous Control 1](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Reinforcement_Learning/05_Continuous_Control_1.pdf) |

## Key ideas

- **MDP** `(S, A, P, R, γ)`. Return `G_t = Σ γ^k r_{t+k+1}`. `V^π(s)` and `Q^π(s,a)` are expected returns.
  **Bellman optimality**: `Q*(s,a) = E[r + γ max_a' Q*(s',a')]`.
- **Q-learning** (off-policy): `Q ← Q + α[r + γ max_a' Q(s',a') − Q]`. **SARSA** (on-policy): uses the action a' that is actually taken next. Exploration: ε-greedy.
- **DQN**: a neural network for Q, plus an **experience replay** buffer and a **target network** for stability. **Double DQN** decouples choosing the action from evaluating it, which reduces overestimation.
- **Policy gradient**: `∇J = E[∇ log π(a|s) · G_t]` (REINFORCE). It has high variance, so subtract a **baseline** to get the advantage `A = Q − V`.
  **Actor-critic**: a critic learns V to compute the advantage (e.g. the TD error).
- **PPO**: clipped surrogate `min(r_t A_t, clip(r_t, 1−ε, 1+ε) A_t)` with `r_t = π_new/π_old`. It is a cheap trust region (TRPO uses a KL constraint).
- **DDPG**: a deterministic actor `μ(s)` and a Q critic for continuous actions, with replay, target networks (soft updates τ) and exploration noise.

## Labs

| Lab | Open |
|---|---|
| Introduction to Reinforcement Learning | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Reinforcement_Learning/Introduction_to_Reinforcement_Learning.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Reinforcement_Learning/Introduction_to_Reinforcement_Learning.ipynb) |
| Demo RL with policies | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Reinforcement_Learning/Demo_RL_with_policies.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Reinforcement_Learning/Demo_RL_with_policies.ipynb) |
| Q Table Learning | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Reinforcement_Learning/Q_Table_Learning.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Reinforcement_Learning/Q_Table_Learning.ipynb) |
| Q-Learning Exercise | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Reinforcement_Learning/Q-Learning_Exercise.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Reinforcement_Learning/Q-Learning_Exercise.ipynb) |
| SARSA | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Reinforcement_Learning/SARSA.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Reinforcement_Learning/SARSA.ipynb) |
| DQN Exercise | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Reinforcement_Learning/DQN_Exercise.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Reinforcement_Learning/DQN_Exercise.ipynb) |
| Reinforce Exercise | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Reinforcement_Learning/Reinforce_Exercise.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Reinforcement_Learning/Reinforce_Exercise.ipynb) |
| ActorCritic Exercise | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Reinforcement_Learning/ActorCritic_Exercise.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Reinforcement_Learning/ActorCritic_Exercise.ipynb) |
| PPO Exercise | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Reinforcement_Learning/PPO_Exercise.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Reinforcement_Learning/PPO_Exercise.ipynb) |
| DDPG (BipedalWalker) | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Reinforcement_Learning/DDPG_Custom_Pytorch_Walker_Exercise.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Reinforcement_Learning/DDPG_Custom_Pytorch_Walker_Exercise.ipynb) |

## Homeworks (solutions next to each one in the official repo)

| Homework | Open |
|---|---|
| Double DQN homework | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Homeworks/RL_Homeworks/Double_DQN_Homework_Assignment.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Homeworks/RL_Homeworks/Double_DQN_Homework_Assignment.ipynb) |
| REINFORCE homework | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Homeworks/RL_Homeworks/Reinforce_Homework_Assignment.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Homeworks/RL_Homeworks/Reinforce_Homework_Assignment.ipynb) |

## Self-check

**1.** Q-learning vs SARSA: which is on-policy, and what is the difference in the update?
<details><summary>Answer</summary>

SARSA is on-policy: it uses `Q(s', a')` for the action actually taken. Q-learning is off-policy: it uses `max_a' Q(s', a')`.
</details>

**2.** Two tricks that stabilise DQN?
<details><summary>Answer</summary>

An experience replay buffer (breaks the correlation between consecutive samples) and a target network (a stable bootstrap target).
</details>

**3.** Why subtract a baseline in REINFORCE?
<details><summary>Answer</summary>

It reduces the variance of the gradient estimate without adding bias, as long as the baseline doesn't depend on the action.
</details>

**4.** What does PPO's clip do?
<details><summary>Answer</summary>

It removes the incentive to push the probability ratio outside [1−ε, 1+ε], which keeps each policy update small and stable.
</details>

**5.** γ = 0.9, rewards 1, 1, 1 then the episode ends. What is G_0?
<details><summary>Answer</summary>

1 + 0.9 + 0.81 = **2.71**.
</details>

Ask the tutor for more: `quiz me on summer week 4`.
