#Write a Python program to add background image and sound to the previously created game.
import pygame
import random
import os


os.chdir(os.path.dirname(os.path.abspath(__file__)))

pygame.init()
pygame.font.init()
pygame.mixer.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Fruit Slicer")
clock = pygame.time.Clock()


game_font = pygame.font.SysFont('Arial', 32, bold=True)
over_font = pygame.font.SysFont('Arial', 64, bold=True)

try:
    slice_sound = pygame.mixer.Sound('slice.mp3')
    bomb_sound = pygame.mixer.Sound('explosion.mp3')
except pygame.error:
    slice_sound = bomb_sound = None

try:
    background = pygame.image.load('background_2.png').convert()
    background = pygame.transform.scale(background, (WIDTH, HEIGHT))
except pygame.error:
    background = pygame.Surface((WIDTH, HEIGHT))
    background.fill((50, 50, 50))

entities = ['melon.jpg', 'orange.jpg', 'pomegranate.jpg', 'bomb.jpg'] 

def generate_entity(entity_name):
    try:
        raw_image = pygame.image.load(entity_name).convert()
        entity_image = pygame.transform.scale(raw_image, (60, 60))
        entity_image.set_colorkey((0, 0, 0)) 
    except pygame.error:
        entity_image = pygame.Surface((40, 40))
        entity_image.fill((255, 0, 0) if 'bomb' not in entity_name else (0, 0, 0))
        
    return {
        'img': entity_image,
        'type': 'bomb' if 'bomb' in entity_name else 'fruit',
        'x': random.randint(100, WIDTH - 100),
        'y': HEIGHT,
        'speed_x': random.randint(-5, 5),
        'speed_y': random.randint(-18, -12),
        'hit': False
    }

def reset_game():
    global score, active_entities, game_over
    score = 0
    game_over = False
    active_entities = [generate_entity(random.choice(entities)) for _ in range(3)]

reset_game()

restart_button_rect = pygame.Rect(WIDTH//2 - 100, HEIGHT//2 + 50, 200, 50)

running = True
while running:
    screen.blit(background, (0, 0))
    mouse_pos = pygame.mouse.get_pos()
    mouse_pressed = pygame.mouse.get_pressed()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN and game_over:
            if restart_button_rect.collidepoint(event.pos):
                reset_game()

    if not game_over:
        for item in active_entities:
            item['x'] += item['speed_x']
            item['y'] += item['speed_y']
            item['speed_y'] += 0.4 

            item_rect = screen.blit(item['img'], (item['x'], item['y']))

            if mouse_pressed[0] and item_rect.collidepoint(mouse_pos) and not item['hit']:
                item['hit'] = True
                if item['type'] == 'bomb':
                    if bomb_sound: bomb_sound.play()
                    game_over = True
                else:
                    score += 1
                    if slice_sound: slice_sound.play()

        active_entities = [e for e in active_entities if e['y'] < HEIGHT and not e['hit']]
        while len(active_entities) < 3:
            active_entities.append(generate_entity(random.choice(entities)))
    else:
        msg = over_font.render("GAME OVER", True, (255, 0, 0))
        screen.blit(msg, (WIDTH//2 - 170, HEIGHT//2 - 50))
        pygame.draw.rect(screen, (200, 200, 200), restart_button_rect) # Button background
        btn_text = game_font.render("RESTART", True, (0, 0, 0))
        screen.blit(btn_text, (restart_button_rect.x + 40, restart_button_rect.y + 5))
    score_surface = game_font.render(f'Score: {score}', True, (255, 255, 255))
    screen.blit(score_surface, (10, 10))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
