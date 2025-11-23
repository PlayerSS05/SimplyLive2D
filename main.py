import pygame
import random
import time

# 初始化
pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("SimpleLive2D")


class Eye:
    def __init__(self):
        self.is_open = True
        self.last_blink = time.time()
        self.next_blink_delay = random.uniform(2.0, 5.0)

    def blink(self):
        current_time = time.time()
        delay = current_time - self.last_blink
        if delay >= self.next_blink_delay:
            self.is_open = False
            pygame.time.set_timer(pygame.USEREVENT, 200)
            self.is_open = True
            print('Blink after', str(delay), 'seconds.\n')
            self.last_blink = current_time
            self.next_blink_delay = random.uniform(2.0, 5.0)


def main():
    running = True
    eye = Eye()
    while running:
        eye.blink()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False


if __name__ == "__main__":
    main()
