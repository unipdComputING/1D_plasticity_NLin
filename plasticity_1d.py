import pygame as pg

class Plasticity_1d:
  GRF_BASE: float = 500.
  GRF_HEIGHT: float = 500.

  def __init__(self, young: float, yield_stress: float, 
               iso_modulus: float = 0.0, 
               kine_modulus: float = 0.0) -> None:
    self.E = young
    self.K = iso_modulus
    self.H = kine_modulus
    self.sy = yield_stress
  # ---------------------------------------------------------------------------
  def set_iso_hardening(self, value):
    self.K = value
  # ---------------------------------------------------------------------------
  def set_kine_hardening(self, value):
    self.H = value
  # ---------------------------------------------------------------------------
  def yield_function(self, stress: float, alpha: float, back_stress: float) -> float:
    return abs(stress - back_stress) - (self.sy + alpha * self.K)
  # ---------------------------------------------------------------------------
  def dyield_function(self, stress: float, back_stress: float) -> float:
      df = 0.0
      if abs(stress - back_stress) != 0.0:
        df = (stress - back_stress) / abs(stress - back_stress)
      return df
  # ---------------------------------------------------------------------------
  def const_mat(self, strain: float, dstrain: float, statev: list[float]) -> tuple[float]:
    strain += dstrain
    pstrain: float = statev[0]
    alpha: float = statev[1]
    back_stress: float = statev[2]
    Dep = self.E
    stress = Dep * (strain - pstrain)

    f: float = self.yield_function(stress, alpha, back_stress)

    if f > 0.0:
      # Return Mapping
      gamma: float = f /(self.E + self.K + self.H)
      df: float = self.dyield_function(stress, back_stress)
      dpstrain: float = gamma * df
      pstrain += dpstrain
      stress = stress - Dep * dpstrain
      #Constitutive Tangent Modulus
      Dep = self.E * (self.K + self.H) / (self.E + self.K + self.H)
      if self.K != 0.:
          alpha += gamma
      if self.H  != 0.:
          back_stress +=  dpstrain * self.H
      stress = self.check_softening_limit(stress, alpha)

    statev[0] = pstrain
    statev[1] = alpha
    statev[2] = back_stress

    return (stress, Dep, statev)
  # ---------------------------------------------------------------------------
  def check_softening_limit(self, stress: float, alpha: float) -> float:
    if (self.sy + alpha * self.K) < 0.0:
      stress = 0.0
    return stress
  # ---------------------------------------------------------------------------
  # ---------------------------------------------------------------------------
  # ---------------------------------------------------------------------------
  # ---------------------------------------------------------------------------
  # ---------------------------------------------------------------------------
  # ---------------------------------------------------------------------------
  # ---------------------------------------------------------------------------
  # ---------------------------------------------------------------------------
  def draw_axes(self, screen: pg, pos_x: float, pos_y: float) -> None:
    pg.draw.line(screen, (0, 0, 0),
                 start_pos=pg.Vector2(pos_x - self.GRF_BASE * 0.5, pos_y), 
                 end_pos  =pg.Vector2(pos_x + self.GRF_BASE * 0.5, pos_y))
    pg.draw.line(screen, (0, 0, 0),
                 start_pos=pg.Vector2(pos_x, pos_y - self.GRF_HEIGHT * 0.5), 
                 end_pos  =pg.Vector2(pos_x, pos_y + self.GRF_HEIGHT * 0.5))
    
  # ---------------------------------------------------------------------------
  def draw(self, screen: pg, 
           stresses: list[float], strains: list[float], 
           position_x: float, position_y: float) -> None:
    
    points: list[pg.Vector2] = []
    dim: int = len(strains)
    if dim > 1:
      for i in range(dim):
        points.append(pg.Vector2(position_x + strains[i] * 100., 
                                 position_y - 0.25 * self.GRF_HEIGHT * stresses[i] / self.sy))
      
      pg.draw.lines(screen, (0, 0, 0), False, points, 2)

    self.draw_axes(screen, position_x, position_y)
  # ---------------------------------------------------------------------------