import pygame
import sys
import time
import random

pygame.init()

WIDTH, HEIGHT = 1000, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Karaoke - 1/2")

# Font lyric & title
font = pygame.font.SysFont("Arial", 60, bold=True)
title_font = pygame.font.SysFont("Comic Sans MS", 28, bold=True)

# Dữ liệu lyric + delay giữa các dòng
lyrics = [
    ("Gio thi con gi nua dau", 1.7),
    ("Anh cung ko muon", 0),
    ("Doi mat em phai u sau", 1.25),
    ("Dem long yeu de gio om noi dau", 1.25),
    ("Dem long yeu de gio om noi dau", 1.20),
    ("Chi mong mua dem nay dung roi", 0.20),
    ("Chang the niu lay doi tay nho be", 0.15),
    ("Cua em de om vao toi", 2.3),
    ("Tinh yeu cu den nhu mot tro choi", 0.25),
    ("Phai dau bao nhieu lan nua", 0),
    ("Thi con tim anh moi dc thanh thoi...", 0.25)
]

SONG_TITLE = "1/2"

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 60, 80)

# Load meme (thay file ảnh nếu cần)
meme = pygame.image.load("meme.jpg")
meme = pygame.transform.scale(meme, (300, 300))

# Sao lấp lánh
stars = []
for _ in range(60):
    x = random.randint(0, WIDTH)
    y = random.randint(0, HEIGHT)
    radius = random.randint(1, 3)
    speed = random.uniform(0.2, 1.2)
    stars.append([x, y, radius, speed])

def draw_stars():
    for s in stars:
        s[1] += s[3]
        if s[1] > HEIGHT:
            s[0] = random.randint(0, WIDTH - 350)
            s[1] = -5
            s[3] = random.uniform(0.2, 1.2)
        pygame.draw.circle(screen, WHITE, (int(s[0]), int(s[1])), s[2])

def draw_heart(surface, x, y, size, color):
    r = size // 2
    pygame.draw.circle(surface, color, (x - r, y - r), r)
    pygame.draw.circle(surface, color, (x + r, y - r), r)
    points = [(x - size, y - r), (x, y + size), (x + size, y - r)]
    pygame.draw.polygon(surface, color, points)

def wrap_text(text, font, max_width):
    words = text.split(" ")
    lines = []
    current = ""
    for w in words:
        test = (current + " " + w).strip()
        if font.size(test)[0] <= max_width:
            current = test
        else:
            if current:
                lines.append(current)
            current = w
    if current:
        lines.append(current)
    return lines

clock = pygame.time.Clock()
speed = 0.06  # tốc độ hiện từng ký tự

for i, (line, delay) in enumerate(lyrics):
    displayed = ""
    for ch in line:
        displayed += ch
        t0 = time.time()
        while time.time() - t0 < speed:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
            screen.fill(BLACK)
            draw_stars()

            max_text_width = WIDTH - (350 + 40)
            lines = wrap_text(displayed, font, max_text_width)

            line_height = font.size("Tg")[1]
            total_h = len(lines) * line_height + (len(lines) - 1) * 10

            y = HEIGHT // 2 - total_h // 2
            for ln in lines:
                ts = font.render(ln, True, WHITE)
                rect = ts.get_rect(center=((WIDTH - 350) // 2, y))
                screen.blit(ts, rect)
                y += line_height + 10

            screen.blit(meme, (WIDTH - 350, HEIGHT // 2 - 150))
            title_surface = title_font.render(SONG_TITLE, True, WHITE)
            title_rect = title_surface.get_rect(center=(WIDTH - 200, HEIGHT // 2 + 180))
            screen.blit(title_surface, title_rect)

            pygame.display.flip()
            clock.tick(60)

    # Giữ dòng vừa hiện thêm theo delay tương ứng
    t_hold = time.time()
    while time.time() - t_hold < delay:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        screen.fill(BLACK)
        draw_stars()
        max_text_width = WIDTH - (350 + 40)
        lines = wrap_text(displayed, font, max_text_width)
        line_height = font.size("Tg")[1]
        total_h = len(lines) * line_height + (len(lines) - 1) * 10
        y = HEIGHT // 2 - total_h // 2
        for ln in lines:
            ts = font.render(ln, True, WHITE)
            rect = ts.get_rect(center=((WIDTH - 350) // 2, y))
            screen.blit(ts, rect)
            y += line_height + 10
        screen.blit(meme, (WIDTH - 350, HEIGHT // 2 - 150))
        title_surface = title_font.render(SONG_TITLE, True, WHITE)
        title_rect = title_surface.get_rect(center=(WIDTH - 200, HEIGHT // 2 + 180))
        screen.blit(title_surface, title_rect)
        pygame.display.flip()
        clock.tick(60)

# Hiệu ứng trái tim cuối
end_time = time.time()
while time.time() - end_time < 5:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    screen.fill(BLACK)
    draw_stars()
    draw_heart(screen, WIDTH // 2 - 60, HEIGHT // 2, 50, RED)
    draw_heart(screen, WIDTH // 2 + 60, HEIGHT // 2, 50, RED)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()
