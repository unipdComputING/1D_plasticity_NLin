import pygame as pg

class Sample:
  BASE: float = 100
  HEIGHT: float = 300
  POISSON: float = 0.1

  def __init__(self):
    self.color_init: tuple[int] = (125, 125, 255)
    self.color: list[int] = [125, 125, 255]
    self.disp: float = 0.0
    self.dx: float = 0.0
    self.strain: float = 0.0
    self.dstrain: float = 0.0
    self.contraction: float = 0.0
    self.offset: tuple[float] = (30, 30)
  # ---------------------------------------------------------------------------
  def reset(self):
    self.disp = 0.0
    self.dx = 0.0
    self.strain = 0.0
    self.dstrain = 0.0
    self.contraction = 0.0
  # ---------------------------------------------------------------------------
  def get_strain(self) -> tuple[float]:
    return (self.strain - self.dstrain, self.dstrain)
  # ---------------------------------------------------------------------------
  def update(self,mouse_y: float) -> None:
    self.disp = mouse_y - self.HEIGHT
    if abs(self.disp) > self.HEIGHT:
      self.disp = self.HEIGHT * self.disp / abs(self.disp)
    self.dstrain = (self.disp / self.HEIGHT) - self.strain
    self.strain += self.dstrain
    self.contraction = -self.strain * self.POISSON
    self.dx = 0.5 * self.contraction * self.BASE
    self.color[0] = self.color_init[0] + int(self.strain * 120)
  # ---------------------------------------------------------------------------
  def draw(self, screen) -> None:
    vertices: list[pg.Vector2] = [
                                  pg.Vector2(self.offset[0], self.offset[1]),
                                  pg.Vector2(self.offset[0] - self.dx, self.offset[1] + (self.HEIGHT + self.disp) * 0.5),
                                  pg.Vector2(self.offset[0], self.offset[1] + (self.HEIGHT + self.disp) * 1.0),
                                  pg.Vector2(self.offset[0] + self.BASE, self.offset[1] + (self.HEIGHT + self.disp) * 1.0),
                                  pg.Vector2(self.offset[0] + self.BASE + self.dx, self.offset[1] + (self.HEIGHT + self.disp) * 0.5),
                                  pg.Vector2(self.offset[0] + self.BASE, self.offset[1]),
                                  ]
    pg.draw.polygon(screen, self.color, vertices, width=0)
    pg.draw.polygon(screen, (0,0,0), vertices, width=2)