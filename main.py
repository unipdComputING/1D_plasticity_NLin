import numpy as np
import pygame

from sample import Sample
from plasticity_1d import Plasticity_1d
from non_linear_iso_hardening import Non_linear_iso_hardening
from slider import Slider

def draw() -> None:
   pygame.init()
   pygame.font.init() 
   screen = pygame.display.set_mode((800, 800))
   screen_font = pygame.font.SysFont('Comic Sans MS', 12)
   clock = pygame.time.Clock()
   running = True
   mouse_check = False

   h1_slider = Slider([500, 670], [0.0, 50.0], title='h1')

   h2_slider = Slider([500, 720], [0.0, 5.0], title='h2')

   sample: Sample = Sample()
   mat: Non_linear_iso_hardening = Non_linear_iso_hardening(2100., 200, 10.0, 1.1)
   STRESS: list[float] = [0]
   STRAIN: list[float] = [0]
   STATEV: list[float] = [0] * 2

   while running:
      screen.fill((255,255,255))
      # pygame.display.flip()
      # poll for events
      # pygame.QUIT event means the user clicked X to close your window
      for event in pygame.event.get():
         if event.type == pygame.QUIT:
            running = False
         elif event.type == pygame.MOUSEBUTTONDOWN:
            mouse_check = True
         elif event.type == pygame.MOUSEBUTTONUP:
            mouse_check = False
         elif event.type == pygame.MOUSEMOTION:
            if mouse_check:
               if pygame.mouse.get_pressed()[0]:
                  x, y = pygame.mouse.get_pos()
                  if x < 400:
                     sample.update(y)
                     (e, de) = sample.get_strain()
                     (s, Dep, STATEV) = mat.const_mat(e, de, STATEV)
                     STRESS.append(s)
                     STRAIN.append(e + de)
                  if h1_slider.mouse_pressdown(x, y):
                     mat.set_h1(h1_slider.get_val())
                     STRESS: list[float] = [0]
                     STRAIN: list[float] = [0]
                     STATEV: list[float] = [0] * 2
                     sample.reset()
                  if h2_slider.mouse_pressdown(x, y):
                     mat.set_h2(h2_slider.get_val())
                     STRESS: list[float] = [0]
                     STRAIN: list[float] = [0]
                     STATEV: list[float] = [0] * 2
                     sample.reset()

      sample.draw(screen)
      pygame.draw.line(screen, (0, 0, 0),start_pos=pygame.Vector2(300, 0), end_pos=pygame.Vector2(300, 800))
      mat.draw(screen, STRESS, STRAIN, 550.0, 400.0)
      h1_slider.draw(screen, screen_font)
      h2_slider.draw(screen, screen_font)
      # flip() the display to put your work on screen
      pygame.display.flip()

      # limits FPS to 60
      # dt is delta time in seconds since last frame, used for framerate-
      # independent physics.
      dt = clock.tick(60) / 1000

   pygame.quit()


if __name__ == '__main__':
  draw()