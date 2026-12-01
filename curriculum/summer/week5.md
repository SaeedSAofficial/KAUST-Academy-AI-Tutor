# Summer week 5: Reinforcement Learning II: SAC, model-based, exploration, real world

Maximum-entropy RL, planning and offline data, the reward problem, and RL for LLMs.

## Schedule and slides (newest official decks)

| Day | Topic | Decks |
|---|---|---|
| 6 | Continuous control II: max-entropy RL, SAC | [06 Continuous Control 2](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Reinforcement_Learning/06_Continuous_Control_2.pdf) |
| 7 | Model-based and offline RL | [08 Model Based and Offline RL](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Reinforcement_Learning/08_Model_Based_and_Offline_RL.pdf) |
| 8 | The reward problem: exploration, bandits, inverse RL | [07 The Reward Problem](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Reinforcement_Learning/07_The_Reward_Problem.pdf) |
| 9 | RL in the real world: RLHF, multi-agent RL, robotics | [09 RL in real world](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Reinforcement_Learning/09_RL_in_real_world.pdf) |
| 10 | Frontiers: meta-RL, multi-task, hierarchical RL | [10 Meta RL Open problems](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Reinforcement_Learning/10_Meta_RL_Open_problems.pdf) |

## Key ideas

- **SAC**: maximise `E[Σ r + α H(π(·|s))]`. A stochastic actor, twin Q critics (take the min to cut overestimation) and an automatically tuned temperature α. Sample-efficient and stable, so it is the default for continuous control.
- **Model-based RL**: learn the dynamics `s' = f(s,a)` and plan with it (MPC with the cross-entropy method), or generate imagined data (Dyna, Dreamer). Much more sample-efficient, but model errors compound.
- **Offline RL**: learn from a fixed dataset. Distribution shift makes Q overestimate unseen actions, so **CQL** pushes their Q-values down.
- **Exploration**: ε-greedy, **UCB** `Q + c√(ln t / N)`, **Thompson sampling**, and intrinsic curiosity / **RND** (novelty = prediction error of a random network). Regret measures the cost of exploring.
- **Inverse RL**: infer the reward from expert demonstrations (MaxEnt IRL).
- **RLHF**: SFT → reward model trained on preference pairs (Bradley-Terry) → PPO with a KL penalty. **DPO** skips the reward model and optimises preferences directly.
  **GRPO** drops the critic and normalises rewards within a group of samples (used for reasoning LLMs).

## Labs

| Lab | Open |
|---|---|
| SAC (Pendulum) | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Reinforcement_Learning/SAC_Custom_Pytorch_Pendulum_Exercise.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Reinforcement_Learning/SAC_Custom_Pytorch_Pendulum_Exercise.ipynb) |
| SAC + SB3 Panda pick-and-place | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Reinforcement_Learning/SAC_SB3_Panda_Pick_And_Place.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Reinforcement_Learning/SAC_SB3_Panda_Pick_And_Place.ipynb) |
| Model-based CEM-MPC | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Reinforcement_Learning/ModelBased_CEM_MPC_Pendulum_Exercise.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Reinforcement_Learning/ModelBased_CEM_MPC_Pendulum_Exercise.ipynb) |
| Offline RL: CQL | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Reinforcement_Learning/Offline_CQL_Pendulum_Exercise.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Reinforcement_Learning/Offline_CQL_Pendulum_Exercise.ipynb) |
| Bandits | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Reinforcement_Learning/Bandits_Explore_vs_Exploit_Exercise.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Reinforcement_Learning/Bandits_Explore_vs_Exploit_Exercise.ipynb) |
| RND exploration | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Reinforcement_Learning/RND_Exploration_MountainCar_Exercise.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Reinforcement_Learning/RND_Exploration_MountainCar_Exercise.ipynb) |
| Max-ent inverse RL | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Reinforcement_Learning/IRL_MaxEnt_Exercise.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Reinforcement_Learning/IRL_MaxEnt_Exercise.ipynb) |
| RLHF: reward model + GRPO | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Reinforcement_Learning/RLHF_RewardModel_GRPO_Exercise.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Reinforcement_Learning/RLHF_RewardModel_GRPO_Exercise.ipynb) |
| DPO on a tiny LM | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Reinforcement_Learning/DPO_TinyLM_Exercise.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Reinforcement_Learning/DPO_TinyLM_Exercise.ipynb) |
| GRPO Flappy Bird | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Reinforcement_Learning/GRPO_Flappy_Bird_Exercise.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Reinforcement_Learning/GRPO_Flappy_Bird_Exercise.ipynb) |
| Multi-agent PPO | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Reinforcement_Learning/Multi_Agent-PPO-SB3_PettingZoo_KAZ.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Reinforcement_Learning/Multi_Agent-PPO-SB3_PettingZoo_KAZ.ipynb) |

## Self-check

**1.** Why does SAC use two Q-networks?
<details><summary>Answer</summary>

Taking the minimum of the twin critics counteracts Q-value overestimation (as in TD3).
</details>

**2.** What problem does CQL address in offline RL?
<details><summary>Answer</summary>

Overestimated Q-values for actions that are not in the dataset (distribution shift). It adds a penalty that lowers their Q.
</details>

**3.** UCB's exploration bonus grows with what, and shrinks with what?
<details><summary>Answer</summary>

It grows (logarithmically) with total time t and shrinks as an arm's pull count N increases.
</details>

**4.** How does DPO differ from PPO-based RLHF?
<details><summary>Answer</summary>

DPO trains the policy directly on preference pairs with a classification-style loss, with no separate reward model and no RL rollouts.
</details>

**5.** What replaces the critic in GRPO?
<details><summary>Answer</summary>

A group baseline: each sample's reward is normalised by the mean and std of the rewards from several samples for the same prompt.
</details>

Ask the tutor for more: `quiz me on summer week 5`.
