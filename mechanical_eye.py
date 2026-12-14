"""MECHANICAL EYE — a fullscreen animated mechanical iris (pygame).

Run:
    pip install pygame
    python mechanical_eye.py

Controls: SPACE restarts the iris opening, ESC exits.
"""
import pygame
import math
import random
import sys

pygame.init()

info = pygame.display.Info()
W, H = info.current_w, info.current_h
screen = pygame.display.set_mode((W, H), pygame.FULLSCREEN)
pygame.display.set_caption("MECHANICAL EYE")
clock = pygame.time.Clock()

S = min(W, H) / 900
CX, CY = W / 2, H / 2
TAU = math.pi * 2

BLACK = (3, 5, 10)
CYAN = (0, 235, 255)
PURPLE = (155, 65, 255)
WHITE = (225, 250, 255)


def sc(v):
    return max(1, int(v * S))


def polar(r, a):
    return (
        CX + math.cos(a) * r * S,
        CY + math.sin(a) * r * S
    )


def ring(r, color, width=1):
    pygame.draw.circle(
        screen, color, (int(CX), int(CY)),
        sc(r), sc(width)
    )


def line(color, p1, p2, width=1):
    pygame.draw.line(
        screen, color,
        (int(p1[0]), int(p1[1])),
        (int(p2[0]), int(p2[1])),
        sc(width)
    )


def glow(pos, radius, color):
    layer = pygame.Surface((W, H), pygame.SRCALPHA)
    for i in range(5, 0, -1):
        r = sc(radius * i / 3)
        alpha = max(3, 18 // i)
        pygame.draw.circle(
            layer, (*color, alpha),
            (int(pos[0]), int(pos[1])), r
        )
    screen.blit(layer, (0, 0), special_flags=pygame.BLEND_ADD)


random.seed()

particles = [
    (random.random(), random.random(), random.randint(1, 3))
    for _ in range(100)
]


def background(t):
    screen.fill(BLACK)

    for x, y, r in particles:
        px = int(x * W)
        py = int((y * H + t * sc(12)) % H)
        pygame.draw.circle(
            screen, (20, 48, 67), (px, py), sc(r)
        )

    for i in range(45):
        a = i * TAU / 45 + t * 0.08
        p = polar(350, a)
        pygame.draw.circle(
            screen, (20, 65, 90),
            (int(p[0]), int(p[1])), sc(1)
        )


def draw_housing(t):
    ring(310, (15, 39, 58), 3)
    ring(300, (20, 90, 110), 2)
    ring(290, (35, 62, 83), 8)
    ring(274, (5, 17, 30), 5)
    ring(263, (35, 105, 135), 2)
    ring(248, (19, 47, 68), 5)
    ring(235, (48, 93, 119), 2)
    ring(225, (8, 20, 35), 5)

    for i in range(36):
        a = i * TAU / 36 + t * 0.025
        line((75, 145, 165), polar(266, a), polar(282, a), 2)

    for i in range(72):
        a = i * TAU / 72 + t * 0.12
        r2 = 306 if i % 3 == 0 else 299
        col = CYAN if i % 9 == 0 else (20, 48, 67)
        line(col, polar(294, a), polar(r2, a), 2)

    for i in range(4):
        a = t * 0.7 + i * TAU / 4
        p = polar(280, a)
        pygame.draw.circle(
            screen, CYAN,
            (int(p[0]), int(p[1])), sc(3)
        )

    for i in range(16):
        a = i * TAU / 16
        p = polar(258, a)
        pygame.draw.circle(
            screen, (110, 155, 175),
            (int(p[0]), int(p[1])), sc(4)
        )
        pygame.draw.circle(
            screen, (12, 27, 43),
            (int(p[0]), int(p[1])), sc(2)
        )


def draw_blades(t, opening):
    aperture = 38 + 125 * opening

    for i in range(9):
        a = i * TAU / 9 + t * 0.16
        a2 = a + 0.58

        points = [
            polar(aperture * 0.42, a),
            polar(214, a + 0.12),
            polar(220, a2),
            polar(aperture * 0.65, a2 - 0.12)
        ]

        points = [(int(x), int(y)) for x, y in points]

        pygame.draw.polygon(screen, (12, 31, 47), points)
        pygame.draw.polygon(screen, (40, 125, 150), points, sc(2))

        line((80, 165, 185), points[0], points[1])
        line((35, 85, 110), points[2], points[3])

        screw = polar(205, a)
        pygame.draw.circle(
            screen, (125, 170, 185),
            (int(screw[0]), int(screw[1])), sc(3)
        )

    ring(aperture, (15, 100, 130), 3)
    ring(aperture * 0.88, CYAN, 1)


def draw_core(t, opening):
    r = max(10, int(75 * opening))

    glow((CX, CY), r * 1.8, CYAN)

    for i in range(8):
        a = i * TAU / 8 - t * 0.8
        line(
            PURPLE if i % 2 else CYAN,
            polar(r * 0.55, a),
            polar(r * 1.45, a + 0.22),
            2
        )

    pygame.draw.circle(screen, (8, 30, 50), (int(CX), int(CY)), sc(r + 12))
    ring(r + 8, (15, 110, 145), 2)
    pygame.draw.circle(screen, (20, 65, 95), (int(CX), int(CY)), sc(r))

    for i in range(24):
        a = i * TAU / 24 + t * 0.45
        line(CYAN, polar(r * 0.7, a), polar(r * 0.9, a))

    pygame.draw.circle(screen, (30, 160, 195), (int(CX), int(CY)), max(3, sc(r // 2)))
    pygame.draw.circle(screen, (175, 250, 255), (int(CX), int(CY)), max(2, sc(r // 5)))
    pygame.draw.circle(screen, WHITE, (int(CX - r * S / 5), int(CY - r * S / 5)), max(2, sc(r // 10)))


def draw_scan(t):
    y = int((t * sc(100)) % H)
    layer = pygame.Surface((W, H), pygame.SRCALPHA)
    pygame.draw.line(layer, (0, 220, 255, 45), (0, y), (W, y), sc(2))
    screen.blit(layer, (0, 0))


def draw_hud(t, opening):
    font = pygame.font.SysFont("consolas", sc(17))
    small = pygame.font.SysFont("consolas", sc(13))

    labels = [
        ("OPTICAL SYSTEM", (25, 28)),
        ("CORE: ACTIVE", (25, 52)),
        ("IRIS: " + str(int(opening * 100)) + "%", (25, 76)),
        ("SCAN: " + str(int(t * 31) % 100) + "%", (25, 100))
    ]

    for txt, (x, y) in labels:
        screen.blit(font.render(txt, True, CYAN), (sc(x), sc(y)))

    pygame.draw.rect(
        screen, (20, 65, 85),
        (sc(25), sc(128), sc(150), sc(5)), sc(1)
    )
    pygame.draw.rect(
        screen, CYAN,
        (sc(27), sc(130), int(sc(146) * opening), sc(1))
    )

    for i in range(4):
        a = t * 0.6 + i * TAU / 4
        line(CYAN, polar(325, a), polar(340, a), 2)

    info = small.render(
        "MECHANICAL OPTICS // SYSTEM ONLINE",
        True, (50, 150, 175)
    )
    screen.blit(info, (sc(25), H - sc(35)))

    controls = small.render("SPACE: RESTART    ESC: EXIT", True, (70, 120, 145))
    screen.blit(
        controls,
        (W - controls.get_width() - sc(25), H - sc(35))
    )


def main():
    running = True
    start_time = pygame.time.get_ticks() / 1000
    restart = start_time

    while running:
        now = pygame.time.get_ticks() / 1000
        t = now - start_time
        elapsed = now - restart

        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                running = False

            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_ESCAPE:
                    running = False
                elif e.key == pygame.K_SPACE:
                    restart = now

        opening = min(1.0, elapsed / 3.0)
        opening = opening * opening * (3 - 2 * opening)

        background(t)
        draw_housing(t)
        draw_blades(t, opening)
        draw_core(t, opening)
        draw_scan(t)
        draw_hud(t, opening)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
