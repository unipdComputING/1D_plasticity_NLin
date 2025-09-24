import pygame as pg

class Slider:
  BASE: float = 200.
  HEIGHT: float = 30.
  def __init__(self, position: list[float], limits: list[float], title: str = ''):
    self.x_fix: float = position[0]
    self.y_fix: float = position[1]
    self.min = limits[0]
    self.max = limits[1]
    self.unit_val: float = 0.0 
    self.title = title
  # ---------------------------------------------------------------------------
  def mouse_pressdown(self, x: float, y: float) -> bool:
    check: bool = False
    limits: list = self.get_limits()
    if limits[0] <= x <= limits[2] and limits[1] <= y <= limits[3]:
      self.move(x)
      check = True
    return check

  # ---------------------------------------------------------------------------
  def move(self, x) -> None:
    if x < self.x_fix:
      self.unit_val = -1
    elif x > self.x_fix + self.BASE:
      self.unit_val = 1
    else:
      self.unit_val = 1. - 2. *  (self.x_fix + self.BASE - x) / self.BASE
  # ---------------------------------------------------------------------------
  def get_val(self):
    return self.min + 0.5 * (1. + self.unit_val) * (self.max - self.min)
  # ---------------------------------------------------------------------------
  def get_limits(self) -> tuple[float]:
    return (self.x_fix, self.y_fix, self.x_fix + self.BASE, self.y_fix + self.HEIGHT)
  # ---------------------------------------------------------------------------
  # ---------------------------------------------------------------------------
  # ---------------------------------------------------------------------------
  # ---------------------------------------------------------------------------
  # ---------------------------------------------------------------------------
  # ---------------------------------------------------------------------------
  # ---------------------------------------------------------------------------
  # ---------------------------------------------------------------------------
  # ---------------------------------------------------------------------------
  # ---------------------------------------------------------------------------
  # ---------------------------------------------------------------------------
  # ---------------------------------------------------------------------------
  # ---------------------------------------------------------------------------
  def draw(self, screen, screen_font):
    pg.draw.rect(screen, (190, 240, 150), [[self.x_fix, self.y_fix], [self.BASE, self.HEIGHT]])
    pg.draw.rect(screen, (0, 0, 0), [[self.x_fix, self.y_fix], [self.BASE, self.HEIGHT]], width=1)
    x: float = self.x_fix + (self.unit_val + 1) * self.BASE * 0.5
    l: float = self.BASE / 10
    pg.draw.rect(screen, (0,0,0), [[x - 0.5 * l, self.y_fix], [l, self.HEIGHT]], width = 2)

    text_title = screen_font.render(self.title, False, (0, 0, 0))
    screen.blit(text_title, (self.x_fix + self.BASE + 10, self.y_fix))

    text_min = screen_font.render(str(self.min), False, (0, 0, 0))
    screen.blit(text_min, (self.x_fix - 20., self.y_fix - 0.5 * self.HEIGHT))
    text_max = screen_font.render(str(self.max), False, (0, 0, 0))
    screen.blit(text_max, (self.x_fix + self.BASE, self.y_fix - 0.5 * self.HEIGHT))
    text_val = screen_font.render(str(self.get_val()), False, (0, 0, 0))
    screen.blit(text_val, (x, self.y_fix + self.HEIGHT))
  # ---------------------------------------------------------------------------