"""
Módulo de Transferência de Calor
=================================
Condução, convecção, radiação e análise térmica.

Conceitos cobertos:
- Condução (Lei de Fourier)
- Convecção forçada e natural
- Números adimensionais (Nu, Re, Pr, Gr, Ra)
- Coeficiente de transferência de calor
- Perfil de temperatura
- Resistência térmica
- Efetividade de trocadores de calor
"""

import numpy as np
from hydrostatics import Fluid

class HeatTransfer:
    """Análise de transferência de calor"""
    
    def __init__(self, fluid: Fluid, g: float = 9.81):
        self.fluid = fluid
        self.g = g
        self.rho = fluid.density
        self.cp = fluid.specific_heat
        self.k = fluid.thermal_conductivity
        self.mu = fluid.viscosity
        self.alpha = self.k / (self.rho * self.cp)  # Difusividade térmica
        
    def prandtl_number(self) -> float:
        """Número de Prandtl: Pr = ν/α = μcp/k"""
        return (self.mu * self.cp) / self.k
    
    def reynolds_number(self, velocity: float, length: float) -> float:
        """Número de Reynolds"""
        return (self.rho * velocity * length) / self.mu
    
    def grashof_number(self, length: float, delta_T: float, T_ref: float) -> float:
        """
        Número de Grashof (convecção natural)
        Gr = g β ΔT L³ / ν²
        """
        beta = 1 / T_ref  # Coeficiente de expansão térmica para gás ideal
        nu = self.mu / self.rho  # Viscosidade cinemática
        
        return (self.g * beta * delta_T * length**3) / nu**2
    
    def rayleigh_number(self, length: float, delta_T: float, T_ref: float) -> float:
        """Número de Rayleigh: Ra = Gr x Pr"""
        Gr = self.grashof_number(length, delta_T, T_ref)
        Pr = self.prandtl_number()
        return Gr * Pr
    
    def nusselt_forced_convection_pipe(self, Re: float, Pr: float, 
                                      L: float, D: float) -> float:
        """
        Número de Nusselt para convecção forçada em tubos
        """
        if Re < 2300:  # Laminar
            # Correlação para escoamento laminar desenvolvido
            Nu = 3.66  # Para fluxo de calor constante
        else:  # Turbulento
            # Correlação de Dittus-Boelter
            if L/D > 10:  # Escoamento desenvolvido
                Nu = 0.023 * Re**0.8 * Pr**0.4
            else:  # Entrada
                Nu = 0.036 * Re**0.8 * Pr**(1/3) * (D/L)**0.055
        
        return Nu
    
    def nusselt_natural_convection_vertical(self, Ra: float) -> float:
        """Número de Nusselt para convecção natural em placa vertical"""
        if Ra < 1e9:  # Laminar
            Nu = 0.59 * Ra**0.25
        else:  # Turbulento
            Nu = 0.1 * Ra**(1/3)
        
        return Nu
    
    def heat_transfer_coefficient(self, Nu: float, length: float) -> float:
        """Coeficiente de transferência de calor convectivo: h = Nu × k / L"""
        return Nu * self.k / length
    
    def conduction_rate(self, k_material: float, area: float, 
                       delta_T: float, thickness: float) -> float:
        """
        Taxa de condução (Lei de Fourier): Q̇ = k A ΔT / L
        
        Args:
            k_material: Condutividade térmica do material (W/m.K)
            area: Área de transferência (m²)
            delta_T: Diferença de temperatura (K)
            thickness: Espessura (m)
        """
        return k_material * area * delta_T / thickness
    
    def convection_rate(self, h: float, area: float, delta_T: float) -> float:
        """Taxa de convecção: Q̇ = h A ΔT"""
        return h * area * delta_T
    
    def thermal_resistance_conduction(self, thickness: float, 
                                     k_material: float, area: float) -> float:
        """Resistência térmica de condução: R = L / (k A)"""
        return thickness / (k_material * area)
    
    def thermal_resistance_convection(self, h: float, area: float) -> float:
        """Resistência térmica de convecção: R = 1 / (h A)"""
        return 1 / (h * area)
    
    def overall_heat_transfer_coefficient(self, resistances: list) -> float:
        """
        Coeficiente global de transferência de calor
        U = 1 / (Σ R)
        """
        R_total = sum(resistances)
        return 1 / R_total
    
    def pipe_heat_loss(self, diameter: float, length: float, T_fluid: float,
                      T_ambient: float, velocity: float,
                      insulation_thickness: float = 0,
                      k_insulation: float = 0.04) -> dict:
        """
        Calcula perda de calor em tubulação
        
        Args:
            diameter: Diâmetro interno (m)
            length: Comprimento (m)
            T_fluid: Temperatura do fluido (°C)
            T_ambient: Temperatura ambiente (°C)
            velocity: Velocidade do fluido (m/s)
            insulation_thickness: Espessura do isolamento (m)
            k_insulation: Condutividade do isolamento (W/m.K)
        """
        # Área interna
        A_inner = np.pi * diameter * length
        
        # Convecção interna
        Re = self.reynolds_number(velocity, diameter)
        Pr = self.prandtl_number()
        Nu_inner = self.nusselt_forced_convection_pipe(Re, Pr, length, diameter)
        h_inner = self.heat_transfer_coefficient(Nu_inner, diameter)
        
        # Resistências térmicas
        R_conv_inner = self.thermal_resistance_convection(h_inner, A_inner)
        
        # Resistência do isolamento (se houver)
        if insulation_thickness > 0:
            r_inner = diameter / 2
            r_outer = r_inner + insulation_thickness
            R_insulation = np.log(r_outer / r_inner) / (2 * np.pi * k_insulation * length)
            A_outer = 2 * np.pi * r_outer * length
        else:
            R_insulation = 0
            A_outer = A_inner
        
        # Convecção externa (natural)
        T_ref = (T_fluid + T_ambient) / 2 + 273.15
        Ra = self.rayleigh_number(diameter, abs(T_fluid - T_ambient), T_ref)
        Nu_outer = self.nusselt_natural_convection_vertical(Ra)
        h_outer = self.heat_transfer_coefficient(Nu_outer, diameter)
        R_conv_outer = self.thermal_resistance_convection(h_outer, A_outer)
        
        # Resistência total
        R_total = R_conv_inner + R_insulation + R_conv_outer
        
        # Taxa de transferência de calor
        Q_dot = (T_fluid - T_ambient) / R_total
        
        return {
            'perda_calor': Q_dot,
            'h_interno': h_inner,
            'h_externo': h_outer,
            'R_total': R_total,
            'Re': Re,
            'Pr': Pr,
            'Nu_interno': Nu_inner,
            'Nu_externo': Nu_outer
        }
    
    def temperature_change_flow(self, mass_flow: float, Q_dot: float,
                               length: float) -> float:
        """
        Variação de temperatura ao longo do escoamento
        ΔT = Q̇ / (ṁ cp)
        """
        return Q_dot / (mass_flow * self.cp)
    
    def heat_exchanger_effectiveness(self, C_min: float, C_max: float,
                                    NTU: float, config: str = 'parallel') -> float:
        """
        Efetividade de trocador de calor (método ε-NTU)
        
        Args:
            C_min: Menor capacidade térmica (W/K)
            C_max: Maior capacidade térmica (W/K)
            NTU: Número de unidades de transferência
            config: 'parallel', 'counterflow', 'crossflow'
        """
        C_r = C_min / C_max
        
        if config == 'parallel':
            eps = (1 - np.exp(-NTU * (1 + C_r))) / (1 + C_r)
        elif config == 'counterflow':
            if C_r < 1:
                eps = (1 - np.exp(-NTU * (1 - C_r))) / (1 - C_r * np.exp(-NTU * (1 - C_r)))
            else:
                eps = NTU / (1 + NTU)
        else:  # crossflow
            eps = 1 - np.exp((np.exp(-NTU * C_r) - 1) / C_r)
        
        return eps

# Propriedades térmicas de materiais comuns
THERMAL_PROPERTIES = {
    'aço': {'k': 50.2, 'rho': 7850, 'cp': 434},
    'cobre': {'k': 401, 'rho': 8960, 'cp': 385},
    'alumínio': {'k': 237, 'rho': 2700, 'cp': 903},
    'concreto': {'k': 1.4, 'rho': 2300, 'cp': 880},
    'vidro': {'k': 0.8, 'rho': 2500, 'cp': 750},
    'isolamento_lã': {'k': 0.04, 'rho': 100, 'cp': 800},
    'isolamento_poliuretano': {'k': 0.026, 'rho': 40, 'cp': 1500},
    'pvc': {'k': 0.19, 'rho': 1380, 'cp': 900}
}
