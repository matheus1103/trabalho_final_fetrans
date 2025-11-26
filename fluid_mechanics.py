"""
Módulo de Mecânica dos Fluidos
===============================
Equação de Bernoulli, perdas de carga, escoamento em dutos.

Conceitos cobertos:
- Equação de Bernoulli entre pontos
- Número de Reynolds
- Fator de atrito (Diagrama de Moody)
- Perdas de carga distribuídas (Darcy-Weisbach)
- Perdas de carga localizadas
- Linha de energia (LEE) e linha piezométrica (LP)
- Perfis de velocidade laminar e turbulento
"""

import numpy as np
from hydrostatics import Fluid

class FluidMechanics:
    """Análise de mecânica dos fluidos"""
    
    def __init__(self, fluid: Fluid, g: float = 9.81):
        self.fluid = fluid
        self.g = g
        self.rho = fluid.density
        self.mu = fluid.viscosity
        
    def reynolds_number(self, velocity: float, diameter: float) -> float:
        """Calcula número de Reynolds"""
        return (self.rho * velocity * diameter) / self.mu
    
    def flow_regime(self, Re: float) -> str:
        """Determina regime de escoamento"""
        if Re < 2300:
            return "Laminar"
        elif Re < 4000:
            return "Transição"
        else:
            return "Turbulento"
    
    def friction_factor_laminar(self, Re: float) -> float:
        """Fator de atrito para regime laminar"""
        return 64 / Re
    
    def friction_factor_turbulent(self, Re: float, roughness: float, 
                                 diameter: float, iterations: int = 10) -> float:
        """
        Fator de atrito para regime turbulento (Colebrook-White)
        Resolvido iterativamente
        """
        eps_d = roughness / diameter
        
        # Aproximação inicial (Swamee-Jain)
        f = 0.25 / (np.log10(eps_d/3.7 + 5.74/Re**0.9))**2
        
        # Iterações para convergência
        for _ in range(iterations):
            f = 0.25 / (np.log10(eps_d/3.7 + 2.51/(Re*np.sqrt(f))))**2
        
        return f
    
    def friction_factor(self, Re: float, roughness: float, diameter: float) -> float:
        """Calcula fator de atrito baseado no regime"""
        if Re < 2300:
            return self.friction_factor_laminar(Re)
        else:
            return self.friction_factor_turbulent(Re, roughness, diameter)
    
    def head_loss_major(self, velocity: float, length: float, 
                       diameter: float, f: float) -> float:
        """Perda de carga distribuída (Darcy-Weisbach)"""
        return f * (length / diameter) * (velocity**2 / (2 * self.g))
    
    def head_loss_minor(self, velocity: float, K: float) -> float:
        """Perda de carga localizada"""
        return K * (velocity**2 / (2 * self.g))
    
    def bernoulli_equation(self, point1: dict, point2: dict, 
                          h_loss: float = 0, h_pump: float = 0, 
                          h_turbine: float = 0) -> dict:
        """
        Equação de Bernoulli entre dois pontos
        
        Args:
            point1: {'z': elevação, 'p': pressão, 'v': velocidade}
            point2: {'z': elevação, 'p': pressão, 'v': velocidade}
            h_loss: Perda de carga total
            h_pump: Altura manométrica de bomba
            h_turbine: Altura de turbina
        """
        # Energia em cada ponto (em metros de coluna de fluido)
        H1 = point1['z'] + (point1['p'] / (self.rho * self.g)) + \
             (point1['v']**2 / (2 * self.g))
        
        H2 = point2['z'] + (point2['p'] / (self.rho * self.g)) + \
             (point2['v']**2 / (2 * self.g))
        
        # Aplicar Bernoulli: H1 + h_pump = H2 + h_turbine + h_loss
        H2_calc = H1 + h_pump - h_turbine - h_loss
        
        return {
            'H1': H1,
            'H2': H2,
            'H2_calculado': H2_calc,
            'erro': abs(H2 - H2_calc),
            'perda_carga': h_loss,
            'energia_bomba': h_pump,
            'energia_turbina': h_turbine
        }
    
    def velocity_profile_laminar(self, r: np.ndarray, R: float, 
                                 u_max: float) -> np.ndarray:
        """Perfil de velocidade laminar (parabólico)"""
        return u_max * (1 - (r/R)**2)
    
    def velocity_profile_turbulent(self, r: np.ndarray, R: float, 
                                   u_max: float, n: float = 7) -> np.ndarray:
        """Perfil de velocidade turbulento (lei de potência 1/n)"""
        return u_max * (1 - r/R)**(1/n)
    
    def pressure_drop(self, velocity: float, length: float, diameter: float,
                     roughness: float, K_local: float = 0) -> dict:
        """Calcula queda de pressão total em tubulação"""
        Re = self.reynolds_number(velocity, diameter)
        f = self.friction_factor(Re, roughness, diameter)
        
        # Perdas
        h_major = self.head_loss_major(velocity, length, diameter, f)
        h_minor = self.head_loss_minor(velocity, K_local)
        h_total = h_major + h_minor
        
        # Conversão para pressão
        dp_major = self.rho * self.g * h_major
        dp_minor = self.rho * self.g * h_minor
        dp_total = self.rho * self.g * h_total
        
        return {
            'Re': Re,
            'regime': self.flow_regime(Re),
            'f': f,
            'h_major': h_major,
            'h_minor': h_minor,
            'h_total': h_total,
            'dp_major': dp_major,
            'dp_minor': dp_minor,
            'dp_total': dp_total
        }
    
    def moody_diagram_data(self, Re_range: np.ndarray, 
                          eps_d_values: list) -> dict:
        """Gera dados para o diagrama de Moody"""
        data = {}
        
        for eps_d in eps_d_values:
            f_values = []
            for Re in Re_range:
                if Re < 2300:
                    f = 64 / Re
                else:
                    # Aproximação Swamee-Jain
                    f = 0.25 / (np.log10(eps_d/3.7 + 5.74/Re**0.9))**2
                f_values.append(f)
            
            data[f'ε/D = {eps_d:.5f}'] = np.array(f_values)
        
        return {
            'Re': Re_range,
            'curvas': data
        }

# Coeficientes de perda localizada típicos
K_VALUES = {
    'entrada_brusca': 0.5,
    'entrada_arredondada': 0.05,
    'saída_brusca': 1.0,
    'cotovelo_90': 0.9,
    'cotovelo_45': 0.4,
    'té_passagem': 0.4,
    'té_saída_lateral': 1.8,
    'válvula_gaveta_aberta': 0.2,
    'válvula_globo_aberta': 10.0,
    'expansão_brusca': lambda A1_A2: (1 - A1_A2)**2,
    'contração_brusca': lambda A2_A1: 0.5 * (1 - A2_A1)
}

# Rugosidades típicas (mm)
ROUGHNESS = {
    'pvc': 0.0015,
    'vidro': 0.0015,
    'aço_comercial': 0.045,
    'aço_galvanizado': 0.15,
    'ferro_fundido': 0.26,
    'concreto': 0.3
}
