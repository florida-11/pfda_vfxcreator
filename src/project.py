import pygame
import random
import math
import glob
import os
from datetime import datetime
import moviepy


class Particle():

    def __init__(self, pos=(0,0), size=8, life=1000, velocity=(0,0),
                 color=(255,180,70)):

        self.pos = pos
        self.size = size
        self.life = life
        self.velocity = velocity
        self.color = pygame.Color(*color)
        self.age = 0
        self.dead = False
        self.alpha = 255
        self.surface = self.update_surface()

    def update(self, dt):
        self.age += dt

        if self.age >= self.life:
            self.dead = True
            self.alpha = 0
            return

        self.alpha = int(255 * (1 - self.age/self.life))
        self.update_pos(dt)

    def update_pos(self, dt):
        x, y = self.pos
        vx, vy = self.velocity

        x += vx * (dt / 1000)
        y += vy * (dt / 1000)

        self.pos = (x, y)

    def update_surface(self):
        surf = pygame.Surface((self.size, self.size), pygame.SRCALPHA)
        center = (self.size // 2, self.size // 2)

        pygame.draw.circle(surf, self.color, center, self.size // 2)
        return surf

    def draw(self, surface):
        if self.dead:
            return

        self.surface.set_alpha(self.alpha)
        x, y = self.pos

        surface.blit(self.surface, (int(x - self.size // 2),
                                    int(y - self.size // 2)))


class ParticleSystem():

    def __init__(self):
        self.particles = []
        self.mode = "burst"
        self.palette_index = 0
        self.palettes = [
            [(255, 90, 40), (255, 170, 50), (255, 235, 150)],
            [(40, 150, 255), (80, 230, 255), (180, 245, 255)],
            [(120, 100, 255), (180, 100, 255), (220, 190, 255)],
            [(40, 190, 90), (100, 255, 150), (200, 255, 180)]
        ]
        self.size_scale = 1.0
        self.life_scale = 1.0

    def spawn_particles(self, pos, velocity, size=8, life=1000,
                        color=(255,180,70)):

        size = max(2, int(size * self.size_scale))
        life = max(100, int(life * self.life_scale))
        
        particle = Particle(pos, size=size, life=life, velocity=velocity,
                            color=color)

        self. particles.append(particle)

    def burst(self, pos):

        for count in range(45):
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(80,260)

            vx = math.cos(angle) * speed
            vy = math.sin(angle) * speed

            size = random.randrange(4, 11)
            life = random.randrange(400, 1001)
            color = self.pick_color()

            self.spawn_particles(pos, (vx, vy), size, life, color)

    def aura(self, pos):

        for count in range(3):
            angle = random.uniform(0, 2 * math.pi)
            radius = random.uniform(25, 65)

            x = pos[0] + math.cos(angle) * radius
            y = pos[1] + math.sin(angle) * radius

            speed = random.uniform(20, 60)
            vx = -math.sin(angle) * speed
            vy = math.cos(angle) * speed

            size = random.randrange(3, 8)
            life = random.randrange(500, 1200)
            color = self.pick_color()

            self.spawn_particles((x,y), (vx, vy), size, life, color)

    def paint_trail(self, pos):

        for count in range(4):
            x = pos[0] + random.randint(-4, 4)
            y = pos[1] + random.randint(-4, 4)

            vx = random.uniform(-20, 20)
            vy = random.uniform(-20, 20)

            size = random.randrange(4, 10)
            life = random.randrange(700, 1500)
            color = self.pick_color()

            self.spawn_particles((x,y), (vx,vy), size, life, color)

    def pick_color(self):
        return random.choice(self.palettes[self.palette_index])

    def change_palette(self):
        self.palette_index = (self.palette_index + 1) % len(self.palettes)

    def adjust_size(self, amount):
        self.size_scale += amount
        self.size_scale = max(0.5, min(2.0, self.size_scale))

    def adjust_life(self, amount):
        self.life_scale += amount
        self.life_scale = max(0.5, min(2.0, self.life_scale))

    def update(self, dt):
        alive_particles = []

        for particle in self.particles:
            particle.update(dt)

            if not particle.dead:
                alive_particles.append(particle)

        self.particles = alive_particles

    def draw(self, surface):
        for particle in self.particles:
            particle.draw(surface)

class FrameRecorder():
    def __init__(self, export_folder):
        self.export_folder = export_folder
        self.fps = 30
        self.total_frames = self.fps * 3
        self.frame_number = 0
        self.elasped = 0
        self.recording = False
        self.folder_path = None
        self.status = "Ready"

    def start(self):
        if self.recording:
            return

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        self.folder_path = os.path.join(self.export_folder, f"take{timestamp}")

        os.makedirs(self.folder_path, exist_ok=True)

        self.frame_number = 0
        self.elapsed = 0
        self.recording = True
        self.status = f"Recording: 0/{self.total_frames}"

    def capture(self, surface, dt):
        if not self.recording:
            return

        self.elapsed += dt
        interval = 1000 / self.fps

        if self.elapsed < interval:
            return

        self.elapsed %= interval
        self.frame_number += 1

        filename = f"frame_{self.frame_number:04d}.png"
        path = os.path.join(self.folder_path, filename)
        pygame.image.save(surface, path)

        self.status = f"Recording: {self.frame_number}/{self.total_frames}"

        if self.frame_number >= self.total_frames:
            self.recording = False
            self.status = "PNG sequece saved"
            print(f"Image sequence saved: {self.folder_path}")

    def save_screenshot(self, surface):
        os.makedirs(self.export_folder, exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        path = os.path.join(self.export_folder, f"screenshot_{timestamp}.png")
        pygame.image.save(surface, path)

        if not self.recording:
            self.status = "Screenshot saved"

        print(f"Screenshot saved: {path}")

    def export_video(self):
        if self.recording:
            print("Finish recording before exporting a video.")
            return

        if self.folder_path is None or self.frame_number < self.total_frames:
            self.status = "Record a sequence first"
            return
        print("Creating MP4...")

        try:
            path = create_timelapse_video(self.folder_path, self.fps)
        except(ImportError, OSError, ValueError) as error:
            self.status = "MP4 Export Failed"
            print(error)
            return

        self.status = "MP4 video saved"
        print(f"Video saved: {path}")

def create_timelapse_video(folder_path, fps):
    try:
        from moviepy import ImageSequenceClip
    except ImportError:
        from moviepy.editor import ImageSequenceClip

    img_seq = glob.glob(os.path.join(folder_path, "frame_*.png"))
    img_seq.sort()

    if not img_seq:
        raise ValueError("No PNG Frames found.")

    clip = ImageSequenceClip(img_seq, fps=fps)
    output_path = os.path.join(folder_path, "effect.mp4")

    try:
        clip.write_videofile(output_path, codec="libx264", audio=False)
    finally:
        clip.close()

    return output_path

def draw_controls(screen, font, vfx, recorder):
    mode_names = {"burst": "Spark Burst",
                  "aura": "Magic Aura",
                  "trail": "Trail Painter"
    }

    palette_names = ["Ember", "Glacier", "Arcane", "Spring"]

    lines = [
        "PARTICLE IMAGINEER",
        f"Mode: {mode_names[vfx.mode]}",
        f"Palette: {palette_names[vfx.palette_index]}",
        f"Size: {vfx.size_scale:.2f}x Life: {vfx.life_scale:.2f}x",
        "",
        "1 Brust | 2 Aura | 3 Trail",
        "C - Change Palette",
        "Up/Down - Particle Size",
        "Left/Right - Particle Lifetime",
        "S - Save screenshot",
        "R - Record 90 frames",
        "V - Export last take as MP4",
        "H - Hide controls | Esc - Exit",
        recorder.status
    ]

    pygame.draw.rect(screen, (0,0,0), (10,10,325, len(lines) * 19 + 20))

    y = 20
    for line in lines:
        text = font.render(line, True, (255,255,255))
        screen.blit(text, (20,y))
        y += 19

def main():

    pygame.init()
    pygame.display.set_caption("Particle Imagineer")
    clock = pygame.time.Clock()
    dt = 0

    resolution = (800, 600)
    screen = pygame.display.set_mode(resolution)
    vfx = ParticleSystem()
    font = pygame.font.SysFont("consolas", 16)
    show_controls = True
    
    save_image = False
    project_folder = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    export_folder = os.path.join(project_folder, "exports")
    recorder = FrameRecorder(export_folder)

    running = True
    while running:

        #Event Loop
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False

                elif event.key == pygame.K_1:
                    vfx.mode = "burst"

                elif event.key == pygame.K_2:
                    vfx.mode = "aura"

                elif event.key == pygame.K_3:
                    vfx.mode = "trail"

                elif event.key == pygame.K_c:
                    vfx.change_palette()

                elif event.key == pygame.K_UP:
                    vfx.adjust_size(0.25)

                elif event.key == pygame.K_DOWN:
                    vfx.adjust_size(-0.25)

                elif event.key == pygame.K_RIGHT:
                    vfx.adjust_life(0.25)

                elif event.key == pygame.K_LEFT:
                    vfx.adjust_life(-0.25)

                elif event.key == pygame.K_h:
                    show_controls = not show_controls

                elif event.key == pygame.K_s:
                    save_image = True

                elif event.key == pygame.K_r:
                    recorder.start()

                elif event.key == pygame.K_v:
                    recorder.export_video()
                    clock.tick()
                    dt = 0

            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if vfx.mode == "burst":
                    vfx.burst(event.pos)

            elif event.type == pygame.MOUSEMOTION:
                if vfx.mode == "trail":
                    vfx.paint_trail(event.pos)

        #Update Event
        if vfx.mode == "aura" and pygame.mouse.get_focused():
            vfx.aura(pygame.mouse.get_pos())

        vfx.update(dt)

        #Render / Display
        background = pygame.Color(12, 15, 24)
        screen.fill(background)
        vfx.draw(screen)

        if save_image:
            recorder.save_screenshot(screen)
            save_image = False

        recorder.capture(screen, dt)

        if show_controls:
            draw_controls(screen, font, vfx, recorder)

        pygame.display.flip()

        dt = clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()