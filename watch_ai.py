# watch_ai.py
from agent import Agent
from game import SnakeGameAI
from model import Linear_QNet

def watch_trained_ai():
    agent = Agent()
    agent.model.load('model.pth')
    agent.epsilon = 0  # no randomness
    game = SnakeGameAI()

    while True:
        state = agent.get_state(game)
        action = agent.get_action(state)
        reward, done, score = game.play_step(action)
        if done:
            game.reset()
            print(f"AI Score: {score} (restarting...)")

if __name__ == "__main__":
    watch_trained_ai()