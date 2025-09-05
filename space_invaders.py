import gymnasium as gym
from stable_baselines3 import DQN
from stable_baselines3.common.atari_wrappers import AtariWrapper

env = gym.make("ALE/SpaceInvaders-v5", frameskip=4, render_mode="human")
env = AtariWrapper(env)
model = DQN.load("dqn_spaceinvaders", env=env)

obs, info = env.reset()
done = False
while True:
    action, _ = model.predict(obs, deterministic=True)
    obs, reward, terminated, truncated, info = env.step(action)
    done = terminated or truncated
    if done:
        obs, info = env.reset()
