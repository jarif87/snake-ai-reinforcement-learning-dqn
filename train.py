# train.py
from agent import Agent
from game import SnakeGameAI
import matplotlib.pyplot as plt

def train(max_games=None):
    plot_scores = []
    plot_mean_scores = []
    total_score = 0
    record = 0
    agent = Agent()
    game = SnakeGameAI()

    game_count = 0
    while max_games is None or game_count < max_games:
        state_old = agent.get_state(game)
        final_move = agent.get_action(state_old)
        reward, done, score = game.play_step(final_move)
        state_new = agent.get_state(game)

        agent.train_short_memory(state_old, final_move, reward, state_new, done)
        agent.remember(state_old, final_move, reward, state_new, done)

        if done:
            game.reset()
            agent.n_games += 1
            game_count += 1
            agent.train_long_memory()

            if score > record:
                record = score
                agent.model.save()

            print(f'Game {agent.n_games} | Score: {score} | Record: {record}')

            plot_scores.append(score)
            total_score += score
            mean_score = total_score / agent.n_games
            plot_mean_scores.append(mean_score)

            if game_count % 10 == 0:
                plt.clf()
                plt.title('Training Progress')
                plt.plot(plot_scores, label='Score')
                plt.plot(plot_mean_scores, label='Mean Score')
                plt.legend()
                plt.pause(0.01)

    plt.show()