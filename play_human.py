# play_human.py
import pygame
import numpy as np
from game import SnakeGameAI, Direction

def _turn_from_keys(current_dir: Direction, keys) -> list[int, int, int]:
    action = [1, 0, 0]
    if keys[pygame.K_LEFT]:
        desired = Direction.LEFT
    elif keys[pygame.K_RIGHT]:
        desired = Direction.RIGHT
    elif keys[pygame.K_UP]:
        desired = Direction.UP
    elif keys[pygame.K_DOWN]:
        desired = Direction.DOWN
    else:
        return action
    clock_wise = [Direction.RIGHT, Direction.DOWN, Direction.LEFT, Direction.UP]
    cur_idx = clock_wise.index(current_dir)
    des_idx = clock_wise.index(desired)
    diff = (des_idx - cur_idx) % 4
    if diff == 0:
        action = [1, 0, 0]
    elif diff == 1 or diff == -3:
        action = [0, 1, 0]
    elif diff == 3 or diff == -1:
        action = [0, 0, 1]
    else:
        action = [1, 0, 0]
    return action

def play_as_human():
    game = SnakeGameAI(display=True)
    clock = pygame.time.Clock()
    SPEED = 12
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
        keys = pygame.key.get_pressed()
        action = _turn_from_keys(game.direction, keys)
        reward, done, score = game.play_step(action)
        clock.tick(SPEED)
        if done:
            print(f"\nGame Over! Final Score: {score}\n")
            print("Press R to restart, Q to quit.")
            waiting = True
            while waiting:
                for ev in pygame.event.get():
                    if ev.type == pygame.QUIT:
                        pygame.quit()
                        return
                    if ev.type == pygame.KEYDOWN:
                        if ev.key == pygame.K_r:
                            game.reset()
                            waiting = False
                        elif ev.key == pygame.K_q:
                            pygame.quit()
                            return

if __name__ == "__main__":
    play_as_human()