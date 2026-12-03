from drawzero import *
import random

fps = 60

class Pickup:
    def __init__(self, x, y, size):
        self.x = x
        self.y = y
        self.color = C.yellow
        self.size = size

    def draw(self):
        filled_rect(self.color, (self.x, self.y), width=self.size, height=self.size)


class Hero:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.size = 35
        self.speed = 600
        self.color = C.red

    def move(self, dx, dy):
        self.x += dx * self.speed / fps
        self.y += dy * self.speed / fps

    def draw(self):
        filled_rect(C.red, (self.x, self.y), width=self.size, height=self.size)

    def collide(self, pickup):
        return self.x + self.size > pickup.x > self.x - pickup.size and \
            self.y + self.size > pickup.y > self.y - pickup.size


def main():
    hero = Hero(500, 500)
    ps = 15
    pickups = [Pickup(random.randrange(0, 1000 - ps), random.randrange(0, 1000 - ps), ps) for _ in range(10)]
    while True:
        clear()
        dx = keyboard.axis(('left', 'a'), ('right', 'd'))
        dy = keyboard.axis(('up', 'w'), ('down', 's'))
        hero.move(dx, dy)
        hero.draw()
        new_pickups = []
        for pickup in pickups:
            if not hero.collide(pickup):
                new_pickups.append(pickup)
                pickup.draw()
        pickups = new_pickups
        tick(fps=fps)


if __name__ == '__main__':
    main()
