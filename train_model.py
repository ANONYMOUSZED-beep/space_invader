import gymnasium as gym
from stable_baselines3 import DQN
from stable_baselines3.common.atari_wrappers import AtariWrapper

env = gym.make("SpaceInvadersNoFrameskip-v4", render_mode=None)
env = AtariWrapper(env) 

model = DQN(
    "CnnPolicy",
    env,
    learning_rate=1e-4,
    buffer_size=200_000,
    learning_starts=50_000,
    batch_size=32,
    train_freq=4,
    target_update_interval=10_000,
    gamma=0.99,
    exploration_fraction=0.1,
    exploration_final_eps=0.01,
    verbose=1,
)
model.learn(total_timesteps=1_000_000)
model.save("dqn_spaceinvaders")
env.close()
