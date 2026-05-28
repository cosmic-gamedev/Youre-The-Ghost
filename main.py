import pygame
import csv
import os
import sys
import math
import json
import base64

pygame.init()
pygame.mixer.init(frequency=44100, size=-16, channels=2, buffer=4096)
clock = pygame.time.Clock()

screen = pygame.display.set_mode((1280, 720), pygame.FULLSCREEN | pygame.SCALED)
pygame.display.set_caption("You're The Ghost")

is_android = hasattr(sys, 'getandroidapilevel')
if is_android:
    mobile = True
else:
    mobile = False

player_size = 50
player_world_x, player_world_y = 0.0, 0.0
player_speed = 300.0
current_level = 1
game_state = "TITLE"
data_not_found = False
camera_x, camera_y = 0, 0
tile_size = 150
tiles = {"W": (48, 25, 52), "E": (0, 255, 0), "S": (0, 0, 255)}
cutscene_fps = 30
current_frame_index = 0
last_frame_index = -1
cutscene_image = None
cutscene_timer = 0.0

animation_timer = 0.25
animation_counter = 0.0
player_frame_idx = 0
shard_frame_idx = 0
guard_frame_idx = 0

show_fps = False
play_sfx = True

level_page = 0
total_levels = 51
levels_per_page = 25

btn_size = 60
touch_up = pygame.FRect(100, 460, btn_size, btn_size)
touch_down = pygame.FRect(100, 600, btn_size, btn_size)
touch_left = pygame.FRect(30, 530, btn_size, btn_size)
touch_right = pygame.FRect(170, 530, btn_size, btn_size)

title_btn_select = pygame.FRect(540, 400, 200, 60)
title_btn_settings = pygame.FRect(540, 480, 200, 60)
title_btn_tutorial = pygame.FRect(540, 560, 200, 60)
title_btn_quit = pygame.FRect(10, 10, 50, 50)

settings_btn_fps = pygame.FRect(540, 300, 200, 60)
settings_btn_sfx = pygame.FRect(540, 380, 200, 60)
settings_btn_back = pygame.FRect(10, 10, 50, 50)
level_select_btn_back = pygame.FRect(10, 10, 50, 50)
tutorial_btn_back = pygame.FRect(10, 10, 50, 50)
playing_btn_back = pygame.FRect(10, 10, 50, 50)

over_btn_retry = pygame.FRect(540, 400, 200, 60)
over_btn_title = pygame.FRect(540, 480, 200, 60)

level_select_btn_prev = pygame.FRect(340, 600, 150, 50)
level_select_btn_next = pygame.FRect(790, 600, 150, 50)

fade_surface = pygame.Surface((32, 32))
fade_surface.fill((0, 0, 0))
fade_alpha = 0.0
fade_speed = 600.0
fade_status = "IDLE"
fade_action = None
fade_target_level = None

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

background_image = pygame.image.load(resource_path("Assets/Background.png")).convert_alpha()
background_image = pygame.transform.scale(background_image, (1280, 720))
font = pygame.font.Font(resource_path("Assets/Megrim-Regular.ttf"), 40)
small_font = pygame.font.Font(resource_path("Assets/Megrim-Regular.ttf"), 25)
title_font = pygame.font.Font(resource_path("Assets/Megrim-Regular.ttf"), 90)

lbl_select = font.render("Play", True, (255, 255, 255))
lbl_settings = font.render("Settings", True, (255, 255, 255))
lbl_tutorial = font.render("Tutorial", True, (255, 255, 255))
lbl_quit = font.render("x", True, (255, 255, 255))
lbl_back = font.render("<", True, (0, 0, 0))
lbl_retry = font.render("Retry", True, (255, 255, 255))
lbl_title = font.render("Title", True, (255, 255, 255))
lbl_prev = small_font.render("Prev", True, (255, 255, 255))
lbl_next = small_font.render("Next", True, (255, 255, 255))
tut_title = font.render("Tutorial", True, (0, 255, 255))
tut_placeholder = small_font.render("Tutorial Images will go here.", True, (255, 255, 255))
node_title_lbl = font.render("Select Node", True, (0, 255, 255))
over_text = font.render("Connection Terminated.", True, (255, 50, 50))

title_string = "You're The Ghost"
shadow_surface = title_font.render(title_string, True, (0, 0, 0))
main_text_surface = title_font.render(title_string, True, (0, 255, 255))
text_w = shadow_surface.get_width()
draw_x = (1280 // 2) - (text_w // 2)
base_y = 200

vignette_mask = pygame.Surface((1280, 720), flags=pygame.SRCALPHA)
vignette_mask.fill((0, 0, 0, 255))
temp_surface = pygame.Surface((640, 360), flags=pygame.SRCALPHA)
for r in range(320, 0, -2):
    val = int(255 * (1 - (r / 320)**2))
    pygame.draw.circle(temp_surface, (val, val, val, val), (320, 180), r)
temp_large = pygame.transform.scale(temp_surface, (1280, 720))
vignette_mask.blit(temp_large, (0, 0), special_flags=pygame.BLEND_RGBA_SUB)
vignette_mask = vignette_mask.convert_alpha()

def draw_loading_screen(percent):
    screen.fill((0, 0, 0))
    screen.blit(background_image, (0, 0))
    loading_text = font.render(f"System Initialising: {percent}%", True, (0, 255, 255))
    screen.blit(loading_text, (640 - loading_text.get_width() // 2, 300))
    bar_width = 400
    bar_height = 30
    fill = (percent / 100) * bar_width
    outline_rect = pygame.FRect(640 - bar_width // 2, 360, bar_width, bar_height)
    fill_rect = pygame.FRect(640 - bar_width // 2, 360, fill, bar_height)
    pygame.draw.rect(screen, (0, 255, 255), outline_rect, 2)
    pygame.draw.rect(screen, (10, 50, 60), fill_rect)
    pygame.display.flip()

load_count = 0
total_assets = 9

def smart_load(file_name, scale_size=None):
    global load_count
    load_count += 1
    path = resource_path(file_name)
    if file_name.endswith((".png", ".jpg")):
        asset = pygame.image.load(path).convert_alpha()
        if scale_size:
            asset = pygame.transform.scale(asset, scale_size)
    else:
        asset = pygame.mixer.Sound(path)
    percent = int((load_count / total_assets) * 100)
    draw_loading_screen(percent)
    return asset

frame_dir = "Assets/IntroFrames"
frame_files = sorted([f for f in os.listdir(frame_dir) if f.endswith(".jpg")]) if os.path.exists(frame_dir) else []
wall_image = smart_load("Assets/Wall.png", (tile_size, tile_size))

transition_sfx = smart_load("Assets/Transition.wav")

player1_image = smart_load("Assets/Player/Player1.png", (player_size, player_size))
player1_image.set_colorkey(player1_image.get_at((0, 0)))
player2_image = smart_load("Assets/Player/Player2.png", (player_size, player_size))
player2_image.set_colorkey(player2_image.get_at((0, 0)))
player3_image = smart_load("Assets/Player/Player3.png", (player_size, player_size))
player3_image.set_colorkey(player3_image.get_at((0, 0)))
player_sprites = (player1_image, player2_image, player3_image)

shard1_image = smart_load("Assets/Shard/Shard1.png", (tile_size, tile_size))
shard1_image.set_colorkey(shard1_image.get_at((0,0)))
shard2_image = smart_load("Assets/Shard/Shard2.png", (tile_size, tile_size))
shard2_image.set_colorkey(shard2_image.get_at((0,0)))
shard3_image = smart_load("Assets/Shard/Shard3.png", (tile_size, tile_size))
shard3_image.set_colorkey(shard3_image.get_at((0,0)))
shard4_image = smart_load("Assets/Shard/Shard4.png", (tile_size, tile_size))
shard4_image.set_colorkey(shard4_image.get_at((0,0)))
shard_sprites = (shard1_image, shard2_image, shard3_image, shard4_image)

guard_alert1_image = smart_load("Assets/Guard/Guard_Alert/Guard_Alert1.png", (70, 70))
guard_alert1_image.set_colorkey(guard_alert1_image.get_at((0, 0)))
guard_alert2_image = smart_load("Assets/Guard/Guard_Alert/Guard_Alert2.png", (70, 70))
guard_alert2_image.set_colorkey(guard_alert2_image.get_at((0, 0)))
guard_alert3_image = smart_load("Assets/Guard/Guard_Alert/Guard_Alert3.png", (70, 70))
guard_alert3_image.set_colorkey(guard_alert3_image.get_at((0, 0)))
guard_alert4_image = smart_load("Assets/Guard/Guard_Alert/Guard_Alert4.png", (70, 70))
guard_alert4_image.set_colorkey(guard_alert4_image.get_at((0, 0)))
guard_alert_sprites = (guard_alert1_image, guard_alert2_image, guard_alert3_image, guard_alert4_image)

guard_patrol1_image = smart_load("Assets/Guard/Guard_Patrol/Guard_Patrol1.png", (70, 70))
guard_patrol1_image.set_colorkey(guard_patrol1_image.get_at((0, 0)))
guard_patrol2_image = smart_load("Assets/Guard/Guard_Patrol/Guard_Patrol2.png", (70, 70))
guard_patrol2_image.set_colorkey(guard_patrol2_image.get_at((0, 0)))
guard_patrol3_image = smart_load("Assets/Guard/Guard_Patrol/Guard_Patrol3.png", (70, 70))
guard_patrol3_image.set_colorkey(guard_patrol3_image.get_at((0, 0)))
guard_patrol4_image = smart_load("Assets/Guard/Guard_Patrol/Guard_Patrol4.png", (70, 70))
guard_patrol4_image.set_colorkey(guard_patrol4_image.get_at((0, 0)))
guard_patrol_sprites = (guard_patrol1_image, guard_patrol2_image, guard_patrol3_image, guard_patrol4_image)

exit_image = smart_load("Assets/Exit.png", (tile_size, tile_size))
exit_image.set_colorkey(exit_image.get_at((0, 0)))

SAVE_FILE = "youre_the_ghost_data.json"
def load_data():
    global data_not_found, SAVE_FILE
    default_data = {"completed_levels": []}
    if not os.path.exists(SAVE_FILE):
        data_not_found = True
        return default_data
    try:
        with open(SAVE_FILE, "rb") as f:
            scrambled_bytes = f.read()
        raw_bytes = base64.b64decode(scrambled_bytes)
        json_string = raw_bytes.decode("utf-8")
        return json.loads(json_string)
    except:
        data_not_found = True
        return default_data

game_data = load_data()

def save_data(data):
    json_string = json.dumps(data)
    raw_bytes = json_string.encode("utf-8")
    scrambled_bytes = base64.b64encode(raw_bytes)
    with open(SAVE_FILE, "wb") as f:
        f.write(scrambled_bytes)

audio_path = "Assets/Introduction.ogg"
if data_not_found:
    cutscene = True
    cutscene_timer = 0.0
    if os.path.exists(audio_path):
        pygame.mixer.music.load(audio_path)
        pygame.mixer.music.set_volume(1)
        pygame.mixer.music.play()
else:
    cutscene = False
    if os.path.exists("Assets/Background.mp3"):
        pygame.mixer.music.load(resource_path("Assets/Background.mp3"))
        pygame.mixer.music.set_volume(1)
        pygame.mixer.music.play()

def update_guard(g, player_world_pos, alert, world_walls, dt):
    if alert:
        g["state"] = "CHASE"
        current_speed = 420
        target = player_world_pos
    else:
        current_speed = g["speed"]
        target = g["waypoints"][g["current_waypoint"]]

    direction = target - g["world_pos"]

    if direction.length_squared() > 25:
        move_step = direction.normalize() * (current_speed * dt)

        g["world_pos"].x += move_step.x
        guard_rect = pygame.FRect(g["world_pos"].x, g["world_pos"].y, g["size"], g["size"])
        for wall in world_walls:
            if guard_rect.colliderect(wall):
                if move_step.x > 0: g["world_pos"].x = wall.left - g["size"]
                if move_step.x < 0: g["world_pos"].x = wall.right

        g["world_pos"].y += move_step.y
        guard_rect = pygame.FRect(g["world_pos"].x, g["world_pos"].y, g["size"], g["size"])
        for wall in world_walls:
            if guard_rect.colliderect(wall):
                if move_step.y > 0: g["world_pos"].y = wall.top - g["size"]
                if move_step.y < 0: g["world_pos"].y = wall.bottom

    elif g["state"] == "PATROL":
        g["current_waypoint"] = (g["current_waypoint"] + 1) % len(g["waypoints"])

def guard_can_see_player(g, player_world_pos, world_walls):
    if g["world_pos"].distance_to(player_world_pos) > g["vision_range"]:
        return False

    line_start = g["world_pos"] + pygame.Vector2(25, 25)
    line_end = player_world_pos + pygame.Vector2(25, 25)

    # Bounding box check to only test walls along the ray trajectory
    min_x = min(line_start.x, line_end.x)
    max_x = max(line_start.x, line_end.x)
    min_y = min(line_start.y, line_end.y)
    max_y = max(line_start.y, line_end.y)
    line_rect = pygame.FRect(min_x, min_y, max_x - min_x, max_y - min_y)

    for wall in world_walls:
        if line_rect.colliderect(wall):
            if wall.clipline(line_start, line_end):
                return False
    return True

def draw_guard(g, screen, cam_x, cam_y):
    global guard_patrol_sprites, guard_alert_sprites, guard_frame_idx
    screen_x = g["world_pos"].x + cam_x - 10
    screen_y = g["world_pos"].y + cam_y - 10
    if g["state"] == "PATROL":
        screen.blit(guard_patrol_sprites[guard_frame_idx], (screen_x, screen_y))
        color = (0, 166, 255)
    else:
        screen.blit(guard_alert_sprites[guard_frame_idx], (screen_x, screen_y))
        color = (255, 0, 0)
    pygame.draw.circle(screen, color, (screen_x+25, screen_y+25), g["vision_range"], 1)

def load_level(level_number):
    global world_walls, guards, shards, exits, player_world_x, player_world_y, alert_mode, current_level

    world_walls, guards, shards, exits = [], [], [], []
    alert_mode = False
    current_level = level_number

    filename = f"LevelData/Level_{level_number}.txt"

    try:
        with open(resource_path(filename)) as file:
            level_data = file.readlines()
    except FileNotFoundError:
        return False

    for r_idx, row in enumerate(level_data):
        clean_row = row.strip().split(',')
        for c_idx, char in enumerate(clean_row):
            x, y = c_idx * tile_size, r_idx * tile_size

            if char == "W":
                world_walls.append(pygame.FRect(x, y, tile_size, tile_size))
            elif char == "S":
                shards.append(pygame.FRect(x, y, tile_size, tile_size))
            elif char == "E":
                exits.append(pygame.FRect(x, y, tile_size, tile_size))
            elif char == "P":
                player_world_x, player_world_y = float(x + player_size), float(y + player_size)
            elif char.startswith("G"):
                parts = char.split("-")
                guard_path = [pygame.Vector2(x, y)]
                curr_x, curr_y = x, y
                for command in parts[1:]:
                    direction, dist = command[0], int(command[1:]) * tile_size
                    if direction == "R": curr_x += dist
                    elif direction == "L": curr_x -= dist
                    elif direction == "D": curr_y += dist
                    elif direction == "U": curr_y -= dist
                    guard_path.append(pygame.Vector2(curr_x, curr_y))

                guards.append({
                    "world_pos": pygame.Vector2(x, y),
                    "waypoints": guard_path, "current_waypoint": 0,
                    "speed": 120, "state": "PATROL", "vision_range": 200, "size": 50
                })
    return True

def get_level_buttons():
    btns = []
    start_x = 240
    start_y = 150
    spacing_x = 160
    spacing_y = 90
    start_idx = level_page * levels_per_page
    for i in range(levels_per_page):
        level_num = start_idx + i + 1
        if level_num > total_levels:
            break
        row = i // 5
        col = i % 5
        rect = pygame.FRect(start_x + col * spacing_x, start_y + row * spacing_y, 100, 60)
        btns.append((rect, level_num))
    return btns

def fps():
    fps = str(int(clock.get_fps()))
    fps_text = font.render(f"FPS: {fps}", True, (255, 255, 255))
    screen.blit(fps_text, (1130, 0))

while True:
    dt = clock.tick(60) / 1000.0
    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if fade_status == "IDLE":
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                m_pos = event.pos
                if game_state == "TITLE" and not cutscene:
                    if title_btn_select.collidepoint(m_pos):
                        fade_action = "GOTO_LEVEL_SELECT"
                        fade_status = "FADE_OUT"
                        transition_sfx.play()
                    elif title_btn_settings.collidepoint(m_pos):
                        fade_action = "GOTO_SETTINGS"
                        fade_status = "FADE_OUT"
                        transition_sfx.play()
                    elif title_btn_tutorial.collidepoint(m_pos):
                        fade_action = "GOTO_TUTORIAL"
                        fade_status = "FADE_OUT"
                        transition_sfx.play()
                    elif title_btn_quit.collidepoint(m_pos):
                        fade_action = "QUIT"
                        fade_status = "FADE_OUT"
                        transition_sfx.play()

                elif game_state == "SETTINGS":
                    if settings_btn_fps.collidepoint(m_pos):
                        show_fps = not show_fps
                    elif settings_btn_sfx.collidepoint(m_pos):
                        play_sfx = not play_sfx
                    elif settings_btn_back.collidepoint(m_pos):
                        fade_action = "GOTO_TITLE"
                        fade_status = "FADE_OUT"
                        transition_sfx.play()

                elif game_state == "TUTORIAL":
                    if tutorial_btn_back.collidepoint(m_pos):
                        fade_action = "GOTO_TITLE"
                        fade_status = "FADE_OUT"
                        transition_sfx.play()
                elif game_state == "LEVEL_SELECT":
                    if level_select_btn_prev.collidepoint(m_pos) and level_page > 0:
                        fade_status = "FADE_OUT"
                        fade_action = "DECREMENT_PAGE"
                        transition_sfx.play()
                    elif level_select_btn_next.collidepoint(m_pos) and level_page < (total_levels // levels_per_page):
                        fade_status = "FADE_OUT"
                        fade_action = "INCREMENT_PAGE"
                        transition_sfx.play()
                    elif level_select_btn_back.collidepoint(m_pos):
                        fade_action = "GOTO_TITLE"
                        transition_sfx.play()
                        fade_status = "FADE_OUT"
                    else:
                        for rect, l_num in get_level_buttons():
                            if rect.collidepoint(m_pos):
                                if l_num == 1 or (l_num - 1) in game_data.get("completed_levels", []):
                                    fade_action = "LOAD_LEVEL"
                                    fade_target_level = l_num
                                    fade_status = "FADE_OUT"
                        transition_sfx.play()

                elif game_state == "GAME_OVER":
                    if over_btn_retry.collidepoint(m_pos):
                        load_level(current_level)
                        game_state = "PLAYING"
                        transition_sfx.play()
                    elif over_btn_title.collidepoint(m_pos):
                        fade_action = "GOTO_TITLE"
                        transition_sfx.play()
                        fade_status = "FADE_OUT"

                elif game_state == "PLAYING":
                    if playing_btn_back.collidepoint(m_pos):
                        fade_action = "LEVEL_SELECT"
                        fade_status = "FADE_OUT"
            if game_state == "TITLE":
                if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                    pygame.mixer.music.stop()
                    cutscene = False

                if cutscene and event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    pygame.mixer.music.stop()
                    cutscene = False

            elif game_state == "GAME_OVER":
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r:
                        load_level(current_level)
                        game_state = "PLAYING"
                    if event.key == pygame.K_t:
                        game_state = "TITLE"

    if fade_status == "FADE_OUT":
        fade_alpha += fade_speed * dt
        if fade_alpha >= 255:
            fade_alpha = 255
            fade_status = "FADE_IN"

            if fade_action == "GOTO_LEVEL_SELECT":
                game_state = "LEVEL_SELECT"
            elif fade_action == "GOTO_SETTINGS":
                game_state = "SETTINGS"
            elif fade_action == "GOTO_TUTORIAL":
                game_state = "TUTORIAL"
            elif fade_action == "GOTO_TITLE":
                game_state = "TITLE"
            elif fade_action == "QUIT":
                pygame.quit()
                sys.exit()
            elif fade_action == "INCREMENT_PAGE":
                level_page += 1
            elif fade_action == "DECREMENT_PAGE":
                level_page -= 1
            elif fade_action == "LOAD_LEVEL":
                if load_level(fade_target_level):
                    game_state = "PLAYING"
                else:
                    game_state = "TITLE"

    elif fade_status == "FADE_IN":
        fade_alpha -= fade_speed * dt
        if fade_alpha <= 0:
            fade_alpha = 0
            fade_status = "IDLE"

    screen.fill((10, 10, 15))

    if game_state == "TITLE":
        if cutscene:
            if pygame.mixer.music.get_busy():
                cutscene_timer += dt
                current_frame_index = int(cutscene_timer * cutscene_fps)

                if current_frame_index < len(frame_files):
                    frame_path = os.path.join(frame_dir, frame_files[current_frame_index])
                    frame_image = pygame.image.load(frame_path).convert()
                    screen.blit(frame_image, (0, 0))
                else:
                    pygame.mixer.music.stop()
                    cutscene = False
                    pygame.mixer.music.load(resource_path("Assets/Background.mp3"))
                    pygame.mixer.music.play(loops=-1)
            else:
                cutscene = False
                pygame.mixer.music.load(resource_path("Assets/Background.mp3"))
                pygame.mixer.music.play(loops=-1)
        else:
            screen.fill((0, 0, 0))
            screen.blit(background_image, (0, 0))

            title_string = "You're The Ghost"
            base_x = 1280 // 2
            base_y = 200

            shadow_text = title_font.render(title_string, True, (0, 0, 0))
            text_w = shadow_text.get_width()
            draw_x = base_x - text_w // 2

            screen.blit(shadow_text, (draw_x - 3, base_y - 3))
            screen.blit(shadow_text, (draw_x + 3, base_y - 3))
            screen.blit(shadow_text, (draw_x - 3, base_y + 3))
            screen.blit(shadow_text, (draw_x + 3, base_y + 3))
            screen.blit(shadow_text, (draw_x - 3, base_y))
            screen.blit(shadow_text, (draw_x + 3, base_y))
            screen.blit(shadow_text, (draw_x, base_y - 3))
            screen.blit(shadow_text, (draw_x, base_y + 3))

            main_text = title_font.render(title_string, True, (0, 0, 0))
            screen.blit(main_text, (draw_x, base_y))

            pygame.draw.rect(screen, (1, 66, 12), title_btn_select)
            pygame.draw.rect(screen, (1, 66, 12), title_btn_settings)
            pygame.draw.rect(screen, (1, 66, 12), title_btn_tutorial)
            pygame.draw.rect(screen, (0, 0, 0), title_btn_select, 2)
            pygame.draw.rect(screen, (0, 0, 0), title_btn_settings, 2)
            pygame.draw.rect(screen, (0, 0, 0), title_btn_tutorial, 2)
            lbl_select = font.render("Play", True, (255, 255, 255))
            lbl_settings = font.render("Settings", True, (255, 255, 255))
            lbl_tutorial = font.render("Tutorial", True, (255, 255, 255))
            lbl_quit = font.render("x", True, (255, 255, 255))

            screen.blit(lbl_select, lbl_select.get_rect(center=title_btn_select.center))
            screen.blit(lbl_settings, lbl_settings.get_rect(center=title_btn_settings.center))
            screen.blit(lbl_tutorial, lbl_tutorial.get_rect(center=title_btn_tutorial.center))
            screen.blit(vignette_mask, (0, 0))
            pygame.draw.rect(screen, (1, 66, 12), title_btn_quit)
            pygame.draw.rect(screen, (0, 0, 0), title_btn_quit, 2)
            screen.blit(lbl_quit, lbl_quit.get_rect(center=title_btn_quit.center))

    elif game_state == "SETTINGS":
        screen.fill((0, 0, 0))
        screen.blit(background_image, (0, 0))
        screen.blit(vignette_mask, (0, 0))

        pygame.draw.rect(screen, (1, 66, 12), settings_btn_fps)
        pygame.draw.rect(screen, (1, 66, 12), settings_btn_sfx)
        pygame.draw.rect(screen, (1, 66, 12), settings_btn_back)
        pygame.draw.rect(screen, (0, 0, 0), settings_btn_fps, 2)
        pygame.draw.rect(screen, (0, 0, 0), settings_btn_sfx, 2)
        pygame.draw.rect(screen, (0, 0, 0), settings_btn_back, 2)

        fps_text = f"FPS: {'ON' if show_fps else 'OFF'}"
        sfx_text = f"SFX: {'ON' if play_sfx else 'OFF'}"

        lbl_fps = font.render(fps_text, True, (0, 0, 0))
        lbl_sfx = font.render(sfx_text, True, (0, 0, 0))
        lbl_back = font.render("<", True, (0, 0, 0))

        screen.blit(lbl_fps, lbl_fps.get_rect(center=settings_btn_fps.center))
        screen.blit(lbl_sfx, lbl_sfx.get_rect(center=settings_btn_sfx.center))
        screen.blit(lbl_back, lbl_back.get_rect(center=settings_btn_back.center))

    elif game_state == "TUTORIAL":
        screen.fill((0, 0, 0))
        screen.blit(background_image, (0, 0))
        screen.blit(vignette_mask, (0, 0))

        tut_title = font.render("Tutorial", True, (0, 255, 255))
        screen.blit(tut_title, tut_title.get_rect(center=(640, 80)))

        tut_placeholder = small_font.render("Tutorial Images will go here.", True, (255, 255, 255))
        screen.blit(tut_placeholder, tut_placeholder.get_rect(center=(640, 360)))

        pygame.draw.rect(screen, (1, 66, 12), tutorial_btn_back)
        pygame.draw.rect(screen, (0, 0, 0), tutorial_btn_back, 2)

        lbl_back = font.render("<", True, (0, 0, 0))
        screen.blit(lbl_back, lbl_back.get_rect(center=tutorial_btn_back.center))

    elif game_state == "LEVEL_SELECT":
        screen.fill((0, 0, 0))
        screen.blit(background_image, (0, 0))
        screen.blit(vignette_mask, (0, 0))

        title_lbl = font.render(f"Select Node", True, (0, 255, 255))
        screen.blit(title_lbl, title_lbl.get_rect(center=(640, 80)))

        for rect, l_num in get_level_buttons():
            unlocked = (l_num == 1) or ((l_num - 1) in game_data.get("completed_levels", []))

            if unlocked:
                pygame.draw.rect(screen, (1, 66, 2), rect)
                pygame.draw.rect(screen, (0, 0, 0), rect, 2)
                lbl = small_font.render(str(l_num), True, (255, 255, 255))
            else:
                pygame.draw.rect(screen, (50, 50, 50), rect)
                pygame.draw.rect(screen, (100, 100, 100), rect, 2)
                lbl = small_font.render("[LOCK]", True, (150, 150, 150))

            screen.blit(lbl, lbl.get_rect(center=rect.center))

        if level_page > 0:
            pygame.draw.rect(screen, (1, 66, 12), level_select_btn_prev)
            pygame.draw.rect(screen, (0, 0, 0), level_select_btn_prev, 2)
            lbl_prev = small_font.render("Prev", True, (255, 255, 255))
            screen.blit(lbl_prev, lbl_prev.get_rect(center=level_select_btn_prev.center))

        if level_page < (total_levels // levels_per_page):
            pygame.draw.rect(screen, (1, 66, 12), level_select_btn_next)
            pygame.draw.rect(screen, (0, 0, 0), level_select_btn_next, 2)
            lbl_next = small_font.render("Next", True, (255, 255, 255))
            screen.blit(lbl_next, lbl_next.get_rect(center=level_select_btn_next.center))

        pygame.draw.rect(screen, (1, 66, 12), level_select_btn_back)
        pygame.draw.rect(screen, (0, 0, 0), level_select_btn_back, 2)
        lbl_back = font.render("<", True, (0, 0, 0))
        screen.blit(lbl_back, lbl_back.get_rect(center=level_select_btn_back.center))

    elif game_state == "GAME_OVER":
        screen.fill((20, 0, 0))
        over_text = font.render("Connection Terminated.", True, (255, 50, 50))
        over_text_rect = over_text.get_rect(center=(640, 300))
        screen.blit(over_text, over_text_rect)

        pygame.draw.rect(screen, (100, 0, 0), over_btn_retry)
        pygame.draw.rect(screen, (100, 0, 0), over_btn_title)
        pygame.draw.rect(screen, (255, 50, 50), over_btn_retry, 2)
        pygame.draw.rect(screen, (255, 50, 50), over_btn_title, 2)

        lbl_retry = font.render("Retry", True, (255, 255, 255))
        lbl_title = font.render("Title", True, (255, 255, 255))

        screen.blit(lbl_retry, lbl_retry.get_rect(center=over_btn_retry.center))
        screen.blit(lbl_title, lbl_title.get_rect(center=over_btn_title.center))

    elif game_state == "PLAYING":
        if fade_status == "IDLE":
            keys = pygame.key.get_pressed()
            m_pos = pygame.mouse.get_pos()
            m_click = pygame.mouse.get_pressed()[0]

            move_left = keys[pygame.K_LEFT] or (m_click and touch_left.collidepoint(m_pos))
            move_right = keys[pygame.K_RIGHT] or (m_click and touch_right.collidepoint(m_pos))
            move_up = keys[pygame.K_UP] or (m_click and touch_up.collidepoint(m_pos))
            move_down = keys[pygame.K_DOWN] or (m_click and touch_down.collidepoint(m_pos))

            if move_left:  player_world_x -= player_speed * dt
            if move_right: player_world_x += player_speed * dt
            player_rect = pygame.FRect(player_world_x, player_world_y, player_size, player_size)
            for wall in world_walls:
                if player_rect.colliderect(wall):
                    if move_right: player_world_x = wall.left - player_size
                    if move_left:  player_world_x = wall.right

            if move_up:    player_world_y -= player_speed * dt
            if move_down:  player_world_y += player_speed * dt
            player_rect = pygame.FRect(player_world_x, player_world_y, player_size, player_size)
            for wall in world_walls:
                if player_rect.colliderect(wall):
                    if move_down: player_world_y = wall.top - player_size
                    if move_up:   player_world_y = wall.bottom

        player_rect = pygame.FRect(player_world_x, player_world_y, player_size, player_size)
        for shard in shards[:]:
            if player_rect.colliderect(shard):
                shards.remove(shard)

        for exit_tile in exits:
            if player_rect.colliderect(exit_tile) and len(shards) == 0 and fade_status == "IDLE":
                if current_level not in game_data.get("completed_levels", []):
                    if "completed_levels" not in game_data:
                        game_data["completed_levels"] = []
                    game_data["completed_levels"].append(current_level)
                    save_data(game_data)

                fade_action = "LOAD_LEVEL"
                fade_target_level = current_level + 1
                fade_status = "FADE_OUT"

        camera_x = (1280 // 2) - int(player_world_x)
        camera_y = (720 // 2) - int(player_world_y)

        bg_x = (camera_x * 0.2) % 1280
        bg_y = (camera_y * 0.2) % 720
        screen.blit(background_image, (bg_x, bg_y))
        screen.blit(background_image, (bg_x - 1280, bg_y))
        screen.blit(background_image, (bg_x, bg_y - 720))
        screen.blit(background_image, (bg_x - 1280, bg_y - 720))

        animation_counter += dt
        if animation_counter >= animation_timer:
            animation_counter = 0.0
            player_frame_idx = (player_frame_idx + 1) % len(player_sprites)
            shard_frame_idx = (shard_frame_idx + 1) % len(shard_sprites)
            guard_frame_idx = (guard_frame_idx + 1) % 4

        # Only blit tiles that are actually visible on screen (culling)
        screen.blits(((wall_image, (w.x + camera_x, w.y + camera_y)) for w in world_walls if -tile_size <= w.x + camera_x < 1280 and -tile_size <= w.y + camera_y < 720))
        screen.blits(((shard_sprites[shard_frame_idx], (s.x + camera_x, s.y + camera_y)) for s in shards if -tile_size <= s.x + camera_x < 1280 and -tile_size <= s.y + camera_y < 720))
        screen.blits(((exit_image, (e.x + camera_x, e.y + camera_y)) for e in exits if -tile_size <= e.x + camera_x < 1280 and -tile_size <= e.y + camera_y < 720))

        player_pos = pygame.Vector2(player_world_x, player_world_y)
        for g in guards:
            if not alert_mode and guard_can_see_player(g, player_pos, world_walls):
                alert_mode = True

            update_guard(g, player_pos, alert_mode, world_walls, dt)
            draw_guard(g, screen, camera_x, camera_y)

            if g["world_pos"].distance_to(player_pos) < 50:
                game_state = "GAME_OVER"

        screen.blit(player_sprites[player_frame_idx], (1280//2 - 25 + player_size//2, 720//2 - 25 + player_size//2))
        screen.blit(vignette_mask, (0, 0))

        if mobile:
            pygame.draw.rect(screen, (0, 255, 255), touch_up, 2)
            pygame.draw.rect(screen, (0, 255, 255), touch_down, 2)
            pygame.draw.rect(screen, (0, 255, 255), touch_left, 2)
            pygame.draw.rect(screen, (0, 255, 255), touch_right, 2)
        pygame.draw.rect(screen, (1, 66, 12), playing_btn_back)
        pygame.draw.rect(screen, (0, 0, 0), playing_btn_back, 2)
        screen.blit(lbl_back, lbl_back.get_rect(center=playing_btn_back.center))
    if fade_status != "IDLE":
        fade_surface.set_alpha(int(fade_alpha))
        scaled_fade = pygame.transform.scale(fade_surface, (1280, 720))
        screen.blit(scaled_fade, (0, 0))
    if show_fps:
        fps()
    pygame.display.flip()
