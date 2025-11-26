"""
Módulo de Hidrostática
======================
Cálculos de pressão hidrostática, forças em superfícies submersas e empuxo.

Conceitos cobertos:
- Pressão em função da profundidade
- Força total em paredes verticais e inclinadas
- Centro de pressão
- Empuxo e flutuação de corpos
- Estabilidade de corpos flutuantes
"""

import numpy as np
from dataclasses import dataclass

@dataclass
class Fluid:
    """Propriedades do fluido"""
    name: str
    density: float  # kg/m³
    viscosity: float  # Pa.s
    specific_heat: float  # J/(kg.K)
    thermal_conductivity: float  # W/(m.K)

# Fluidos comuns
WATER = Fluid("Água", 1000, 0.001, 4186, 0.6)
AIR = Fluid("Ar", 1.225, 1.81e-5, 1005, 0.026)

class HydrostaticAnalysis:
    """Análise de hidrostática completa"""
    
    def __init__(self, fluid: Fluid, g: float = 9.81):
        self.fluid = fluid
        self.g = g
        self.rho = fluid.density
        
    def pressure(self, depth: float, p_atm: float = 101325) -> dict:
        """Calcula pressão em uma profundidade"""
        p_hydrostatic = self.rho * self.g * depth
        p_absolute = p_atm + p_hydrostatic
        p_gauge = p_hydrostatic
        
        return {
            'hidrostática': p_hydrostatic,
            'absoluta': p_absolute,
            'manométrica': p_gauge,
            'profundidade': depth,
            'em_atm': p_absolute / 101325
        }
    
    def force_on_vertical_wall(self, height: float, width: float) -> dict:
        """Calcula força em parede vertical submersa"""
        F_total = 0.5 * self.rho * self.g * height**2 * width
        y_cp = (2/3) * height
        p_centroid = self.rho * self.g * (height / 2)
        
        return {
            'força_total': F_total,
            'centro_pressão': y_cp,
            'pressão_centroide': p_centroid,
            'área': height * width
        }
    
    def buoyancy(self, volume: float) -> dict:
        """Calcula empuxo em corpo submerso"""
        F_buoyancy = self.rho * self.g * volume
        m_displaced = self.rho * volume
        
        return {
            'empuxo': F_buoyancy,
            'massa_deslocada': m_displaced,
            'volume': volume
        }
    
    def floating_equilibrium(self, object_mass: float, object_volume: float) -> dict:
        """Analisa equilíbrio de corpo flutuante"""
        W = object_mass * self.g
        rho_obj = object_mass / object_volume
        V_submerged = object_mass / self.rho
        fraction_submerged = V_submerged / object_volume
        F_b = self.buoyancy(V_submerged)['empuxo']
        
        if rho_obj < self.rho:
            status = "FLUTUA"
        elif rho_obj == self.rho:
            status = "EQUILÍBRIO NEUTRO"
        else:
            status = "AFUNDA"
        
        return {
            'status': status,
            'peso': W,
            'empuxo': F_b,
            'densidade_objeto': rho_obj,
            'fração_submersa': fraction_submerged * 100
        }
