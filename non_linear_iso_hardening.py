import pygame as pg
import numpy as np
import math

class Non_linear_iso_hardening:
  TOLL: float = 0.00001
  MAX_ITER: int = 50
  GRF_BASE: float = 500.
  GRF_HEIGHT: float = 500.

  def __init__(self, young: float, yield_stress: float, 
               h1: float = 0.0, 
               h2: float = 0.0) -> None:
    self.E = young
    self.h1 = h1
    self.h2 = h2
    self.sy = yield_stress
  # ---------------------------------------------------------------------------
  def set_h1(self, value) -> None:
    self.h1 = value
  # ---------------------------------------------------------------------------
  def set_h2(self, value) -> None:
    self.h2 = value
  # ---------------------------------------------------------------------------
  def hardening(self, alpha: float) -> float:
    return self.sy + self.h1 * (1.0 - math.exp(-self.h2 * alpha))
  # ---------------------------------------------------------------------------
  def dhardening_dalpha(self, alpha: float) -> float:
    return -self.h1 * self.h2 * math.exp(-self.h2 * alpha)
  # ---------------------------------------------------------------------------
  def yield_function(self, stress: float, alpha: float) -> float:
    return abs(stress) - self.hardening(alpha)
  # ---------------------------------------------------------------------------
  def dyield_function(self, stress: float) -> float:
      df = 0.0
      if abs(stress) != 0.0:
        df = (stress) / abs(stress)
      return df
  # ---------------------------------------------------------------------------
  def ddyield_function(self, stress: float) -> float:
    return 0.0
  # ---------------------------------------------------------------------------
  def dyield_function_dgamma(self, alpha) -> float:
    return -self.dhardening_dalpha(alpha) * 1.0
  # ---------------------------------------------------------------------------
  def residual(self, stress, trStress, dpstrain) -> float:
    return stress - trStress + self.E * dpstrain
  # ---------------------------------------------------------------------------
  def dredisual(self, ddf_dds: float) -> float:
    return 1.0 + self.E * ddf_dds
  # ---------------------------------------------------------------------------
  def dresidual_dgamma(self, df_ds: float) -> float:
    return self.E * df_ds
  # ---------------------------------------------------------------------------
  def const_mat(self, strain: float, dstrain: float, statev: list[float]) -> tuple[float]:
    strain += dstrain
    pstrain: float = statev[0]
    alpha: float = statev[1]
    Dep = self.E
    stress = Dep * (strain - pstrain)

    f: float = self.yield_function(stress, alpha)

    if f > 0.0:
      trstress: float = stress
      pstrain_old: float = pstrain
      alpha_old: float = alpha
      gamma: float = 0
      # Return Mapping
      x: np = np.array([stress, gamma])
      r: float = 1.0
      B: np = np.array([f, r])
      cont: int = 0
      while abs(f) > self.TOLL and abs(r) > self.TOLL:
        df_ds: float = self.dyield_function(stress)
        ddf_dds: float = self.ddyield_function(stress)
        df_dg: float = self.dyield_function_dgamma(alpha)
        dr_ds: float = self.dredisual(ddf_dds)
        dr_dg: float = self.dresidual_dgamma(df_ds)
        A: np = np.array([[df_ds, df_dg], 
                          [dr_ds, dr_dg]])
        dx: np = -np.matmul(np.linalg.inv(A), B)
        x = x + dx
        stress = x[0]
        gamma = x[1]
        dpstrain: float = gamma * df_ds
        pstrain = pstrain_old + dpstrain
        alpha = alpha_old + gamma # $\dot{alpha} = gamma$
        f = self.yield_function(stress, alpha)
        r = self.residual(stress, trstress, dpstrain)
        B[0] = f
        B[1] = r
        cont += 1
        if cont >= self.MAX_ITER:
          print('ERROR: convergence not found')
          break
      #Constitutive Tangent Modulus

    statev[0] = pstrain
    statev[1] = alpha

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