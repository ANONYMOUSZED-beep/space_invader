# 🚀 Space Invader RL Agent

A Deep Reinforcement Learning agent that learns to play Space Invaders using Deep Q-Network (DQN) algorithm.

![Space Invaders](https://upload.wikimedia.org/wikipedia/en/2/20/SpaceInvaders-Gameplay.jpg)

## 🎯 Overview

This project implements a Deep Q-Network (DQN) agent using Stable-Baselines3 to master the classic Atari game Space Invaders. The agent learns through trial and error, gradually improving its performance by maximizing the game score.

## 🛠️ Tech Stack

- **Python 3.11+**
- **Gymnasium** - OpenAI Gym successor for RL environments
- **Stable-Baselines3** - High-quality RL algorithms
- **PyTorch** - Deep learning framework
- **OpenCV** - Computer vision for image processing
- **ALE (Arcade Learning Environment)** - Atari game emulation

## 📋 Features

- ✅ DQN implementation with CNN policy
- ✅ Atari preprocessing (grayscale, frame stacking, etc.)
- ✅ Experience replay buffer
- ✅ Target network for stable training
- ✅ Epsilon-greedy exploration strategy
- ✅ Model saving and loading
- ✅ Real-time gameplay visualization

## 🚀 Quick Start

### Prerequisites

- Python 3.11 or higher
- Git

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd space-invader-rl-agent
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv .venv
   
   # On Windows
   .venv\Scripts\activate
   
   # On macOS/Linux
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install gymnasium[atari]==0.28.1 stable-baselines3==2.0.0 ale-py==0.8.1 shimmy==2.0.0 opencv-python autorom
   ```

4. **Install Atari ROMs** (Required for legal gameplay)
   ```bash
   AutoROM --accept-license
   ```

## 🎮 Usage

### Training the Agent

Train a new DQN agent from scratch:

```bash
python train_model.py
```

**Training Parameters:**
- **Total timesteps:** 1,000,000
- **Learning rate:** 1e-4
- **Buffer size:** 200,000
- **Batch size:** 32
- **Exploration:** ε-greedy (0.1 → 0.01)

The training process will:
- Display progress metrics every few episodes
- Save the trained model as `dqn_spaceinvaders.zip`
- Take several hours to complete on CPU

### Running the Trained Agent

Watch your trained agent play Space Invaders:

```bash
python space_invaders.py
```

This will:
- Load the saved model
- Open a game window
- Display the agent playing in real-time
- Automatically restart when the game ends

## 📊 Training Progress

During training, you'll see metrics like:

```
----------------------------------
| rollout/            |          |
|    ep_len_mean      | 171      |
|    ep_rew_mean      | 2.82     |
|    exploration_rate | 0.953    |
| time/               |          |
|    episodes         | 28       |
|    fps              | 845      |
|    time_elapsed     | 5        |
|    total_timesteps  | 4796     |
----------------------------------
```

**Key Metrics:**
- `ep_rew_mean`: Average reward per episode (higher is better)
- `ep_len_mean`: Average episode length
- `exploration_rate`: Current ε value for exploration
- `fps`: Training speed (frames per second)

## 🧠 Algorithm Details

### DQN (Deep Q-Network)

The agent uses DQN with the following architecture:

- **Input:** 84x84x4 grayscale frames (4 stacked frames)
- **Network:** Convolutional Neural Network
- **Output:** Q-values for each action
- **Loss:** Huber loss between predicted and target Q-values

### Preprocessing

Atari frames are preprocessed using:
- **Grayscale conversion:** RGB → Grayscale
- **Resizing:** 210x160 → 84x84
- **Frame stacking:** 4 consecutive frames
- **Reward clipping:** [-1, 0, 1]

## 📁 Project Structure

```
space-invader-rl-agent/
├── train_model.py          # Training script
├── space_invaders.py       # Inference/gameplay script
├── dqn_spaceinvaders.zip   # Saved model (after training)
├── .venv/                  # Virtual environment
└── README.md              # This file
```

## 🎯 Performance

A well-trained agent typically achieves:
- **Average Score:** 200-500 points
- **Episode Length:** 1000+ frames
- **Success Rate:** Consistently outperforms random actions

## 🔧 Customization

### Modify Training Parameters

Edit `train_model.py` to adjust:

```python
model = DQN(
    "CnnPolicy",
    env,
    learning_rate=1e-4,        # Learning rate
    buffer_size=200_000,       # Replay buffer size
    learning_starts=50_000,    # When to start training
    batch_size=32,            # Mini-batch size
    train_freq=4,             # Training frequency
    target_update_interval=10_000,  # Target network update
    gamma=0.99,               # Discount factor
    exploration_fraction=0.1,  # Exploration schedule
    exploration_final_eps=0.01, # Final exploration rate
    verbose=1,
)
```

### Change Environment

Try other Atari games:

```python
# Other available games
env = gym.make("BreakoutNoFrameskip-v4")
env = gym.make("PongNoFrameskip-v4")
env = gym.make("SeaquestNoFrameskip-v4")
```

## 🐛 Troubleshooting

### Common Issues

1. **"No module named gymnasium"**
   - Ensure virtual environment is activated
   - Reinstall packages: `pip install gymnasium[atari]`

2. **"Namespace ALE not found"**
   - Install Atari ROMs: `AutoROM --accept-license`
   - Install ale-py: `pip install ale-py`

3. **"OpenCV error"**
   - Install OpenCV: `pip install opencv-python`

4. **Training is slow**
   - Consider using GPU with PyTorch CUDA
   - Reduce total_timesteps for faster testing

## 📚 References

- [Stable-Baselines3 Documentation](https://stable-baselines3.readthedocs.io/)
- [Gymnasium Documentation](https://gymnasium.farama.org/)
- [DQN Paper: "Human-level control through deep reinforcement learning"](https://www.nature.com/articles/nature14236)
- [Atari Preprocessing Guide](https://stable-baselines3.readthedocs.io/en/master/common/atari_wrappers.html)

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 🙏 Acknowledgments

- OpenAI for Gymnasium
- Stable-Baselines3 team for the excellent RL library
- Atari and the Arcade Learning Environment
- The reinforcement learning community

---

**Happy Gaming! 🎮**

*Built with ❤️ and reinforcement learning*
