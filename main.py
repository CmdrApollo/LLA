import pygame
import math
import json
import random

import numpy as np

from lupa import LuaRuntime

pygame.init()

FONT = pygame.font.SysFont("cozettevector", 36)

WIDTH, HEIGHT = 960, 720
window = pygame.Window(title="Lola's Lunar Adventure", size=(WIDTH, HEIGHT))
screen = window.get_surface()

item_size = (64, 64)

SONGS = {
    "Under the Stars": "songs/under-the-stars.wav",
    "Under the Broken Moon": "songs/under-the-broken-moon.wav",
    "Star Road": "songs/star-road.wav",
    "Let's Fight": "songs/lets-fight.wav",
}

VOICES = {
    "voice 1": [
        pygame.mixer.Sound("voices/voice1/clip1.wav"),
        pygame.mixer.Sound("voices/voice1/clip2.wav"),
        pygame.mixer.Sound("voices/voice1/clip3.wav"),
        pygame.mixer.Sound("voices/voice1/clip4.wav"),
        pygame.mixer.Sound("voices/voice1/clip5.wav")
    ],
    "voice 2": [
        pygame.mixer.Sound("voices/voice2/clip1.wav"),
        pygame.mixer.Sound("voices/voice2/clip2.wav"),
        pygame.mixer.Sound("voices/voice2/clip3.wav"),
        pygame.mixer.Sound("voices/voice2/clip4.wav"),
        pygame.mixer.Sound("voices/voice2/clip5.wav")
    ],
    "voice 3": [
        pygame.mixer.Sound("voices/voice3/clip1.wav"),
        pygame.mixer.Sound("voices/voice3/clip2.wav"),
        pygame.mixer.Sound("voices/voice3/clip3.wav"),
        pygame.mixer.Sound("voices/voice3/clip4.wav"),
        pygame.mixer.Sound("voices/voice3/clip5.wav")
    ],
    "voice 4": [
        pygame.mixer.Sound("voices/voice4/clip1.wav"),
        pygame.mixer.Sound("voices/voice4/clip2.wav"),
        pygame.mixer.Sound("voices/voice4/clip3.wav"),
        pygame.mixer.Sound("voices/voice4/clip4.wav"),
        pygame.mixer.Sound("voices/voice4/clip5.wav")
    ],
    "voice 5": [
        pygame.mixer.Sound("voices/voice5/clip1.wav"),
        pygame.mixer.Sound("voices/voice5/clip2.wav"),
        pygame.mixer.Sound("voices/voice5/clip3.wav"),
        pygame.mixer.Sound("voices/voice5/clip4.wav"),
        pygame.mixer.Sound("voices/voice5/clip5.wav")
    ]
}

SOUNDS = {
    "rumble": pygame.mixer.Sound("sounds/rumble.wav"),
    "crash": pygame.mixer.Sound("sounds/crash.wav"),
    "twinkle": pygame.mixer.Sound("sounds/twinkle.wav")
}

ITEM_IMAGES = {
    "rope": pygame.transform.scale(pygame.image.load("items/rope.png").convert_alpha(), item_size)
}

def draw_star(win, x, y, scale=10, rotation=0, col='lightyellow'):
    points = [
        [
            math.cos(math.radians(rotation + -90 + i * 36)) * (scale if i % 2 == 0 else scale / 2),
            math.sin(math.radians(rotation + -90 + i * 36)) * (scale if i % 2 == 0 else scale / 2)
        ]
        for i in range(10)
    ]

    pygame.draw.polygon(win, col, [[p[0] + x, p[1] + y] for p in points])

def lerp(a, b, t):
    return a + (b - a) * t

def clamp(a, minimum, maximum):
    return min(max(minimum, a), maximum)

class BodyPart:
    def __init__(self, image, x=[], y=[], rotation=[], flip_x=[], flip_y=[]):
        self.image = pygame.transform.scale_by(image, 2) 
        self.x = x
        self.y = y
        self.rotation = rotation
        self.flip_x = flip_x
        self.flip_y = flip_y

        self.frame = 0
        self.max_frame = min(len(x), len(y), len(rotation), len(flip_x), len(flip_y))
    
    def draw(self, screen, ox, oy):
        x = self.x[int(self.frame)]
        # x = lerp(self.x[int(self.frame)], self.x[int(self.frame + 1) % self.max_frame], self.frame - int(self.frame))
        y = self.y[int(self.frame)]
        # y = lerp(self.y[int(self.frame)], self.y[int(self.frame + 1) % self.max_frame], self.frame - int(self.frame))
        rot = self.rotation[int(self.frame)]
        # rot = lerp(self.rotation[int(self.frame)], self.rotation[int(self.frame + 1) % self.max_frame], self.frame - int(self.frame))
        screen.blit(img := pygame.transform.rotate(
            pygame.transform.flip(
                self.image,
                self.flip_x[int(self.frame)],
                self.flip_y[int(self.frame)]
            ),
            rot
        ), (x - img.get_width() / 2 + ox, y - img.get_height() / 2 + oy))

class Animation:
    def __init__(self, parts: list[BodyPart], speed=3):
        self.parts = parts

        self.speed = speed

        self.frame = 0
    
    def update(self, delta):
        self.frame += self.speed * delta

        for part in self.parts:
            part.frame = self.frame % part.max_frame

    def draw(self, screen, ox, oy):
        for p in self.parts:
            p.draw(screen, ox, oy)

def main():
    clock = pygame.time.Clock()
    delta = 0

    room = {}

    def load_anim(filename):
        # Load animation data
        animation = json.load(open(filename, 'r'))

        # Create BodyParts with empty lists
        walk = Animation([
            BodyPart(pygame.image.load("parts/limbs/leg1.png"), [], [], [], [], []),
            BodyPart(pygame.image.load("parts/limbs/leg1.png"), [], [], [], [], []),
            BodyPart(pygame.image.load("parts/bodies/body2.png"), [], [], [], [], []),
            BodyPart(pygame.image.load("parts/limbs/arm2.png"), [], [], [], [], []),
            BodyPart(pygame.image.load("parts/limbs/arm2.png"), [], [], [], [], []),
            BodyPart(pygame.image.load(f"parts/heads/head2{"Idle" if "idle" in filename else ""}.png"), [], [], [], [], [])
        ], 5 if "walk" in filename else 3)

        min_x, max_x = 100, 0
        min_y, max_y = 100, 0

        # Fill BodyPart lists with animation data
        for frame in animation:
            for i, part in enumerate(frame):
                p = walk.parts[i]
                p.x.append(part["x"] * 2)
                p.y.append(part["y"] * 2)
                min_x = min(min_x, p.x[-1])
                max_x = max(max_x, p.x[-1])
                min_y = min(min_y, p.y[-1])
                max_y = max(max_y, p.y[-1])
                p.rotation.append(part["rotation"])
                p.flip_x.append(part["flip_x"])
                p.flip_y.append(part["flip_y"])

        walk.box = pygame.Rect(min_x, min_y, max_x - min_x, max_y - min_y)

        walk.box.y += walk.box.height / 2
        walk.box.height /= 2

        # Set max_frame for each part
        for p in walk.parts:
            p.max_frame = min(len(p.x), len(p.y), len(p.rotation), len(p.flip_x), len(p.flip_y))

        return walk

    idle = load_anim("idle.json")
    walk = load_anim("walk.json")
    main_character = idle

    player_x, player_y = 100, HEIGHT - 200
    target_x, target_y = player_x, player_y

    player_items = []

    dialogue = {}
    queued_dialogue = []
    current_idx = 0

    def queue_dialogue(block):
        nonlocal dialogue, queued_dialogue

        if len(dialogue.items()) == 0:
            dialogue = block
        else:
            queued_dialogue.append(block)

    show_dialogue = False
    player_control = False

    camera = pygame.Vector2(0, 0)

    class SceneCharacter:
        def __init__(self):
            self.name = ""
            self.color = ""
            self.voice = ""
        
        def say(self, text):
            nonlocal show_dialogue

            if not show_dialogue:
                dialogue.clear()
                show_dialogue = True

            queue_dialogue({
                "text": text,
                "speaker": self.name,
                "speaker_color": self.color,
                "voice": self.voice
            })

    class SceneItem:
        def __init__(self):
            self.name = ""
            self.image = ""
            self.x = 0
            self.y = 0
            self.radius = 0
        
        def distanceToPlayer(self):
            return math.sqrt(pow(self.x - player_x, 2) + pow(self.y - player_y, 2))

        def onclick(self):
            pass
    
        def oninteract(self, itemName):
            pass

    class SceneCollider:
        def __init__(self, x, y, w, h):
            self.x, self.y, self.w, self.h = x, y, w, h
            self.rect = pygame.Rect(x, y, w, h)
        
        def oncollide(self):
            pass

    class SceneEngine:
        def __init__(self):
            self.items = []
            self.colliders = []
        
            self.should_load = False
            self.scene_to_load = ""
            self.new_music = True
            self.with_sfx = None

        def getItem(self, item):
            nonlocal player_items

            player_items.append(self.items.pop(self.items.index(item)).name)

        def removeItem(self, item):
            nonlocal player_items

            player_items.remove(item)

        def removeCollider(self, collider):
            self.colliders.remove(collider)

        def loadScene(self, options):
            path = options["scene"]
            newMusic = options["newMusic"] if "newMusic" in options else True
            withSFX = options["withSFX"] if "withSFX" in options else None

            self.should_load = True
            self.scene_to_load = path
            self.new_music = newMusic
            self.with_sfx = withSFX

        def coldef(self, x, y, w, h):
            self.colliders.append(SceneCollider(x, y, w, h))
            return self.colliders[-1]

        def scenedef(self, options):
            nonlocal room, player_x, player_y, target_x, target_y

            width = options["width"] if "width" in options else screen.width
            height = options["height"] if "height" in options else screen.height

            player_x = target_x = options["playerX"] if "playerX" in options else screen.width / 2
            player_y = target_y = options["playerY"] if "playerY" in options else (screen.height * 2) / 3

            if "background" in options and options["background"] is not None:
                room["background"] = pygame.transform.scale(pygame.image.load(options["background"]).convert_alpha(), (width, height))
            else:
                room["background"] = None

            if "foreground" in options and options["foreground"] is not None:
                room["foreground"] = pygame.transform.scale(pygame.image.load(options["foreground"]).convert_alpha(), (width, height))
            else:
                room["foreground"] = None
            
            if "music" in options and options["music"] is not None:
                room["music"] = options["music"]
            else:
                room["music"] = None

        def chardef(self, name, color, voice_path):
            character = SceneCharacter()
            character.name = name
            character.color = color
            character.voice = voice_path

            return character
    
        def itemdef(self, name, image, x, y, radius):
            item = SceneItem()
            item.name = name
            if image is not None:
                item.image = pygame.transform.scale_by(pygame.image.load(image).convert_alpha(), 3)
            else:
                item.image = image
            item.x = x
            item.y = y
            item.radius = radius
            self.items.append(item)
            return item

    engine = None

    def load_scene(path):
        nonlocal engine, camera

        engine = SceneEngine()

        lua_code = open(path).read()
        
        lua = LuaRuntime(unpack_returned_tuples=True)
        lua_globals = lua.globals()
        lua_globals.engine = engine

        try:
            lua.execute(lua_code)
        except Exception as e:
            print(f"Lua error: {e}")
            exit(1)

        if room["music"] is not None:
            pygame.mixer.music.load(SONGS[room["music"]])
            pygame.mixer.music.play(-1, fade_ms=500)
        
        camera.x = clamp(player_x - screen.width / 2, 0, room["background"].get_width() - screen.width)

    load_scene("scenes/nighttime/nighttime.lua")

    load_time = 0.0

    held_item = None

    running = True
    while running:
        delta = clock.tick_busy_loop(60.0) / 1000.0

        if show_dialogue:
            old_idx = current_idx
            current_idx = min(current_idx + delta * 15, len(dialogue["text"]))
            if int(old_idx) != int(current_idx) and dialogue["text"][:int(current_idx)][-1].isalnum():
                random.choice(VOICES[dialogue["voice"]]).play()
        else:
            current_idx = 0

        mx, my = pygame.mouse.get_pos()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if show_dialogue:
                        if current_idx == len(dialogue["text"]):
                            if len(queued_dialogue):
                                dialogue = queued_dialogue.pop(0)
                                current_idx = 0
                            else:
                                show_dialogue = False
                        else:
                            current_idx = len(dialogue["text"])
                    elif not load_time:
                        spacing = 10
                        x = WIDTH - item_size[0] - spacing
                        y = spacing

                        for item in player_items:
                            if item in ITEM_IMAGES:
                                rect = pygame.Rect(x - 5, y - 5, item_size[0] + 10, item_size[1] + 10)
                                if rect.collidepoint(mx, my):
                                    if held_item == item:
                                        held_item = None
                                    else:
                                        held_item = item

                        mx += camera.x
                        my += camera.y
                        for item in engine.items:
                            if math.sqrt(pow(item.x - mx, 2) + pow(item.y - my, 2)) < item.radius:
                                if held_item is not None:
                                    item.oninteract(held_item)
                                    held_item = None
                                else:
                                    item.onclick()

        if not show_dialogue and engine.should_load:
            if load_time == 0 and engine.new_music:
                pygame.mixer.music.fadeout(500)
            load_time += delta
            if load_time >= 1.0:
                load_time = 1.0
    
                if engine.with_sfx is not None:
                    SOUNDS[engine.with_sfx].play()

                load_scene(engine.scene_to_load)
        elif load_time:
            load_time = max(0, load_time - delta)

        player_control = not show_dialogue

        keys = pygame.key.get_pressed()

        move = pygame.Vector2()

        if player_control:
            move.x = (keys[pygame.K_d] - keys[pygame.K_a])
            move.y = (keys[pygame.K_s] - keys[pygame.K_w])

            if move.magnitude() > 0.1:
                move = move.normalize() * 175 * delta
                main_character = walk

                if move.x < 0:
                    main_character.parts[-1].flip_x = [True for _ in range(4)]
                else:
                    main_character.parts[-1].flip_x = [False for _ in range(4)]
            else:
                main_character = idle
        else:
            main_character = idle

        target_y = clamp(target_y + move.y, (HEIGHT * 2) // 3 - main_character.box.y, HEIGHT - main_character.box.y - main_character.box.height)

        box = main_character.box

        player_rect = pygame.Rect(target_x + box.x, target_y + box.y, box.width, box.height)

        for collider in engine.colliders:
            if move.y != 0:
                if collider.rect.colliderect(player_rect):
                    if move.y > 0:
                        # moving downwards
                        target_y = (collider.rect.top - box.y) - box.height
                    elif move.y < 0:
                        target_y = (collider.rect.bottom - box.y)
                    
                    collider.oncollide()
        
        target_x = clamp(target_x + move.x, main_character.box.width / 2, room["background"].get_width() - main_character.box.width / 2)

        player_rect = pygame.Rect(target_x + box.x, target_y + box.y, box.width, box.height)
        for collider in engine.colliders:
            if move.x != 0:
                if collider.rect.colliderect(player_rect):
                    if move.x > 0:
                        # moving rightwards
                        target_x = collider.rect.left - box.width / 2
                    elif move.x < 0:
                        target_x = collider.rect.right + box.width / 2

                    collider.oncollide()

        player_x = lerp(player_x, target_x, 0.25)
        player_y = lerp(player_y, target_y, 0.25)

        main_character.update(delta)

        camera.x = lerp(camera.x, clamp(player_x - screen.width / 2, 0, room["background"].get_width() - screen.width), 0.1)

        screen.fill('black')

        screen.blit(room['background'], -camera)

        for i in range(len(engine.items)):
            if engine.items[i].y <= player_y:
                for item in engine.items:
                    if item.image is not None:
                        screen.blit(item.image, (item.x - item.image.get_width() / 2 - camera.x, item.y - item.image.get_height() / 2 - camera.y))

        main_character.draw(screen, player_x - camera.x, player_y - camera.y)

        for i in range(len(engine.items)):
            if engine.items[i].y > player_y:
                for item in engine.items:
                    if item.image is not None:
                        screen.blit(item.image, (item.x - item.image.get_width() / 2 - camera.x, item.y - item.image.get_height() / 2 - camera.y))

        if room['foreground'] is not None:
            screen.blit(room['foreground'], -camera)

        spacing = 10
        x = WIDTH - item_size[0] - spacing
        y = spacing

        for item in player_items:
            if item in ITEM_IMAGES:
                pygame.draw.rect(screen, 'black', (x - 5, y - 5, item_size[0] + 10, item_size[1] + 10))
                pygame.draw.rect(screen, 'white', (x - 5, y - 5, item_size[0] + 10, item_size[1] + 10), 1)

                if item != held_item:
                    screen.blit(ITEM_IMAGES[item], (x, y))

                x -= item_size[0] + spacing

        if held_item in ITEM_IMAGES:
            screen.blit(ITEM_IMAGES[held_item], (mx, my))

        if show_dialogue:
            pygame.draw.rect(screen, 'black', (5, 5, WIDTH - 10, HEIGHT // 3 - 10))
            pygame.draw.rect(screen, 'white', (5, 5, WIDTH - 10, HEIGHT // 3 - 10), 1)
            pygame.draw.rect(screen, 'black', (5, HEIGHT // 3 - 5, FONT.size(dialogue["speaker"])[0] + 10, 50))
            pygame.draw.rect(screen, 'white', (5, HEIGHT // 3 - 5, FONT.size(dialogue["speaker"])[0] + 10, 50), 1)

            screen.blit(FONT.render(dialogue["text"][:int(current_idx)], False, 'white', 'black', WIDTH - 20), (10, 10))
            screen.blit(FONT.render(dialogue["speaker"], False, dialogue["speaker_color"]), (10, HEIGHT // 3))

        if load_time:
            black_screen = pygame.Surface(window.size, pygame.SRCALPHA)
            black_screen.fill('black')

            black_screen.set_alpha(255 * load_time)

            screen.blit(black_screen)

        window.flip()

    pygame.quit()

if __name__ == "__main__":
    main()