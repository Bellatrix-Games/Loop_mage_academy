"""A standalone visual preview, not a replacement for the terminal game."""

import math
import random

try:
    import pygame
except ImportError as exc:
    raise SystemExit(
        "The visual demo needs Pygame. Install it with: python -m pip install pygame"
    ) from exc

import lazerus_the_academy_trials as game


WIDTH, HEIGHT = 960, 600
FPS = 60
PROJECTILE_SECONDS = 0.65
PLAYER_POS = (225, 325)
TARGET_POS = (715, 310)


class Demo:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Lazerus: The Academy Trials - Visual Demo")
        self.clock = pygame.time.Clock()
        self.title_font = pygame.font.Font(None, 42)
        self.font = pygame.font.Font(None, 27)
        self.small_font = pygame.font.Font(None, 21)
        self.cast_button = pygame.Rect(38, 517, 198, 50)
        self.reset_button = pygame.Rect(250, 517, 160, 50)
        self.stars = [
            (random.randrange(WIDTH), random.randrange(70, 385), random.randrange(1, 3))
            for _ in range(70)
        ]
        self.elapsed = 0.0
        self.reset()

    def reset(self):
        self.mage = game.LoopMage()
        self.target_hp = 20
        self.projectile = None
        self.impact = 0.0
        self.last_damage = 0
        self.message = "Cast Spark to test your magic."

    def cast(self):
        if self.projectile is not None:
            return
        if self.target_hp <= 0:
            self.message = "The target is defeated. Reset to try again."
            return
        cost = game.SPELL_DATA["Spark"][3]
        if self.mage.mana < cost:
            self.message = "Not enough mana. Reset to try again."
            return
        self.mage.mana -= cost
        self.projectile = 0.0
        self.message = "Spark is flying toward the target!"

    def update(self, dt):
        self.elapsed += dt
        self.impact = max(0.0, self.impact - dt)
        if self.projectile is not None:
            self.projectile += dt
            if self.projectile >= PROJECTILE_SECONDS:
                self.projectile = None
                low, high = game.spell_damage_range("Spark")
                self.last_damage = random.randint(low, high)
                self.target_hp = max(0, self.target_hp - self.last_damage)
                self.impact = 0.6
                self.message = (
                    "Target defeated! Reset to try again."
                    if self.target_hp == 0
                    else f"Spark dealt {self.last_damage} damage!"
                )

    def text(self, text, x, y, color=(225, 226, 245), font=None):
        surface = (font or self.font).render(text, True, color)
        self.screen.blit(surface, (x, y))

    def bar(self, x, y, width, value, maximum, color):
        pygame.draw.rect(self.screen, (36, 40, 65), (x, y, width, 13), border_radius=6)
        filled = round(width * max(0, min(value, maximum)) / maximum)
        if filled:
            pygame.draw.rect(self.screen, color, (x, y, filled, 13), border_radius=6)

    def draw(self):
        screen = self.screen
        screen.fill((13, 14, 33))
        for x, y, radius in self.stars:
            glow = int(145 + 50 * math.sin(self.elapsed * 2 + x))
            pygame.draw.circle(screen, (glow // 2, glow // 2, glow), (x, y), radius)

        pygame.draw.rect(screen, (26, 28, 54), (0, 384, WIDTH, 216))
        pygame.draw.line(screen, (96, 69, 132), (0, 384), (WIDTH, 384), 2)
        for x in range(0, WIDTH, 80):
            pygame.draw.line(screen, (35, 38, 69), (x, 384), (x - 90, 490), 1)

        self.text("LAZERUS", 36, 25, (226, 202, 255), self.title_font)
        self.text("THE ACADEMY TRIALS  /  VISUAL DEMO", 37, 63, (155, 151, 196), self.small_font)
        self.text("APPRENTICE", 48, 109, (188, 180, 226), self.small_font)
        self.text(f"HP   {self.mage.hp}/{self.mage.max_hp}", 48, 133)
        self.bar(48, 158, 180, self.mage.hp, self.mage.max_hp, (228, 90, 117))
        self.text(f"MANA   {self.mage.mana}/{self.mage.max_mana}", 48, 183)
        self.bar(48, 208, 180, self.mage.mana, self.mage.max_mana, (92, 161, 255))

        self.text("TRAINING TARGET", 710, 109, (188, 180, 226), self.small_font)
        self.text(f"HP   {self.target_hp}/20", 710, 133)
        self.bar(710, 158, 180, self.target_hp, 20, (228, 90, 117))

        bob = int(5 * math.sin(self.elapsed * 2))
        px, py = PLAYER_POS
        pygame.draw.ellipse(screen, (12, 12, 25), (px - 70, 368, 140, 20))
        pygame.draw.polygon(screen, (75, 58, 135), [(px, py - 47 + bob), (px - 47, py + 45 + bob), (px + 47, py + 45 + bob)])
        pygame.draw.circle(screen, (222, 189, 172), (px, py - 49 + bob), 18)
        pygame.draw.polygon(screen, (104, 79, 175), [(px - 32, py - 58 + bob), (px + 31, py - 58 + bob), (px + 2, py - 105 + bob)])
        pygame.draw.line(screen, (175, 147, 110), (px + 40, py + 35 + bob), (px + 58, py - 48 + bob), 5)
        pygame.draw.circle(screen, (134, 203, 255), (px + 58, py - 48 + bob), 8)

        tx, ty = TARGET_POS
        target_color = (246, 202, 255) if self.impact else (151, 94, 195)
        if self.target_hp == 0:
            target_color = (70, 64, 87)
        pygame.draw.ellipse(screen, (12, 12, 25), (tx - 63, 368, 126, 20))
        pygame.draw.polygon(screen, target_color, [(tx, ty - 72 + bob), (tx + 47, ty + bob), (tx, ty + 65 + bob), (tx - 47, ty + bob)])
        pygame.draw.polygon(screen, (211, 166, 236), [(tx, ty - 58 + bob), (tx + 22, ty + bob), (tx, ty + 46 + bob)], 2)

        if self.projectile is not None:
            progress = min(1.0, self.projectile / PROJECTILE_SECONDS)
            x = int(px + 58 + (tx - px - 58) * progress)
            y = int(py - 48 + (ty - py + 48) * progress - 45 * math.sin(math.pi * progress))
            for radius, color in ((25, (44, 75, 135)), (16, (85, 151, 232)), (8, (220, 244, 255))):
                pygame.draw.circle(screen, color, (x, y), radius)
        if self.impact:
            self.text(f"-{self.last_damage}", tx - 14, ty - 115 - int((0.6 - self.impact) * 35), (255, 222, 135), self.title_font)

        pygame.draw.rect(screen, (19, 20, 42), (22, 428, 916, 155), border_radius=12)
        pygame.draw.rect(screen, (73, 62, 108), (22, 428, 916, 155), 1, border_radius=12)
        self.text("LAZERUS", 40, 444, (198, 164, 255), self.small_font)
        self.text(self.message, 40, 471)
        self.button(self.cast_button, "CAST SPARK  [1]", (98, 74, 160))
        self.button(self.reset_button, "RESET  [R]", (51, 54, 83))
        self.text("Visual preview only - no save or campaign changes", 478, 535, (151, 149, 177), self.small_font)
        pygame.display.flip()

    def button(self, rect, label, color):
        pygame.draw.rect(self.screen, color, rect, border_radius=8)
        surface = self.small_font.render(label, True, (245, 240, 255))
        self.screen.blit(surface, surface.get_rect(center=rect.center))

    def run(self):
        running = True
        while running:
            dt = min(self.clock.tick(FPS) / 1000, 0.1)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key in (pygame.K_1, pygame.K_SPACE):
                        self.cast()
                    elif event.key == pygame.K_r:
                        self.reset()
                    elif event.key == pygame.K_ESCAPE:
                        running = False
                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    if self.cast_button.collidepoint(event.pos):
                        self.cast()
                    elif self.reset_button.collidepoint(event.pos):
                        self.reset()
            self.update(dt)
            self.draw()
        pygame.quit()


if __name__ == "__main__":
    Demo().run()
