"""
Módulo de Termodinâmica
=======================
Trabalho, energia, manômetros, conservação de energia e massa.

Conceitos cobertos:
- Conceito mecânico de energia
- Trabalho de eixo (bombas e turbinas)
- Trabalho de fluxo
- Manômetros e medidas de pressão
- Conservação de energia (1ª Lei para volumes de controle)
- Conservação de massa
- Eficiência de máquinas
"""

import numpy as np
from hydrostatics import Fluid

class Thermodynamics:
    """Análise termodinâmica de sistemas de fluidos"""
    
    def __init__(self, fluid: Fluid, g: float = 9.81):
        self.fluid = fluid
        self.g = g
        self.rho = fluid.density
        self.cp = fluid.specific_heat
        
    def flow_work(self, pressure: float, volume_flow: float) -> float:
        """Trabalho de fluxo (W = p * V_dot)"""
        return pressure * volume_flow
    
    def kinetic_energy_rate(self, mass_flow: float, velocity: float) -> float:
        """Taxa de energia cinética"""
        return 0.5 * mass_flow * velocity**2
    
    def potential_energy_rate(self, mass_flow: float, height: float) -> float:
        """Taxa de energia potencial"""
        return mass_flow * self.g * height
    
    def pump_power(self, volume_flow: float, head: float, efficiency: float = 0.75) -> dict:
        """
        Potência de bomba
        
        Args:
            volume_flow: Vazão volumétrica (m³/s)
            head: Altura manométrica (m)
            efficiency: Eficiência da bomba
        """
        # Potência hidráulica
        P_hydraulic = self.rho * self.g * volume_flow * head
        
        # Potência no eixo (considerando eficiência)
        P_shaft = P_hydraulic / efficiency
        
        # Potência elétrica (considerando eficiência do motor ~0.9)
        P_electric = P_shaft / 0.9
        
        return {
            'potência_hidráulica': P_hydraulic,
            'potência_eixo': P_shaft,
            'potência_elétrica': P_electric,
            'eficiência': efficiency,
            'vazão': volume_flow,
            'altura': head
        }
    
    def turbine_power(self, volume_flow: float, head: float, 
                     efficiency: float = 0.85) -> dict:
        """
        Potência de turbina
        
        Args:
            volume_flow: Vazão volumétrica (m³/s)
            head: Altura de queda (m)
            efficiency: Eficiência da turbina
        """
        # Potência hidráulica disponível
        P_hydraulic = self.rho * self.g * volume_flow * head
        
        # Potência no eixo (considerando eficiência)
        P_shaft = P_hydraulic * efficiency
        
        # Potência elétrica (considerando eficiência do gerador ~0.95)
        P_electric = P_shaft * 0.95
        
        return {
            'potência_hidráulica': P_hydraulic,
            'potência_eixo': P_shaft,
            'potência_elétrica': P_electric,
            'eficiência': efficiency,
            'vazão': volume_flow,
            'altura': head
        }
    
    def energy_balance(self, inlet: dict, outlet: dict, 
                      Q_dot: float = 0, W_dot: float = 0) -> dict:
        """
        Balanço de energia para volume de controle (1ª Lei)
        Q̇ - Ẇ = ṁ[(h₂-h₁) + (V₂²-V₁²)/2 + g(z₂-z₁)]
        
        Args:
            inlet: {'p': Pa, 'T': K, 'v': m/s, 'z': m}
            outlet: {'p': Pa, 'T': K, 'v': m/s, 'z': m}
            Q_dot: Taxa de transferência de calor (W) - positivo para dentro
            W_dot: Taxa de trabalho (W) - positivo para fora
        """
        # Para líquido incompressível: h₂-h₁ ≈ cp(T₂-T₁) + (p₂-p₁)/ρ
        delta_h = self.cp * (outlet['T'] - inlet['T']) + \
                  (outlet['p'] - inlet['p']) / self.rho
        
        # Variação de energia cinética
        delta_ke = 0.5 * (outlet['v']**2 - inlet['v']**2)
        
        # Variação de energia potencial
        delta_pe = self.g * (outlet['z'] - inlet['z'])
        
        # Energia total específica
        delta_e = delta_h + delta_ke + delta_pe
        
        return {
            'delta_entalpia': delta_h,
            'delta_EC': delta_ke,
            'delta_EP': delta_pe,
            'delta_energia_total': delta_e,
            'calor': Q_dot,
            'trabalho': W_dot
        }
    
    def mass_balance(self, inlets: list, outlets: list) -> dict:
        """
        Balanço de massa: Σṁ_in = Σṁ_out
        
        Args:
            inlets: Lista de dicts [{'A': área, 'v': velocidade}, ...]
            outlets: Lista de dicts [{'A': área, 'v': velocidade}, ...]
        """
        m_dot_in = sum(self.rho * inlet['A'] * inlet['v'] for inlet in inlets)
        m_dot_out = sum(self.rho * outlet['A'] * outlet['v'] for outlet in outlets)
        
        balance_error = abs(m_dot_in - m_dot_out)
        
        return {
            'vazão_mássica_entrada': m_dot_in,
            'vazão_mássica_saída': m_dot_out,
            'erro_balanço': balance_error,
            'conservado': balance_error < 1e-6
        }
    
    def manometer_u_tube(self, h1: float, h2: float, 
                        rho_manometer: float = 13600) -> float:
        """
        Calcula diferença de pressão em manômetro de tubo em U
        
        Args:
            h1, h2: Alturas das colunas (m)
            rho_manometer: Densidade do fluido manométrico (mercúrio = 13600 kg/m³)
        """
        delta_p = (rho_manometer - self.rho) * self.g * abs(h2 - h1)
        return delta_p
    
    def manometer_differential(self, h_diff: float, 
                              rho_manometer: float = 13600) -> float:
        """
        Manômetro diferencial
        
        Args:
            h_diff: Diferença de altura do fluido manométrico (m)
            rho_manometer: Densidade do fluido manométrico
        """
        return (rho_manometer - self.rho) * self.g * h_diff
    
    def piezometer(self, h: float) -> float:
        """
        Piezômetro simples - mede pressão manométrica
        
        Args:
            h: Altura da coluna de fluido (m)
        """
        return self.rho * self.g * h
    
    def economic_analysis(self, power_kW: float, hours_per_year: float,
                         electricity_cost: float = 0.15) -> dict:
        """
        Análise econômica de operação
        
        Args:
            power_kW: Potência em kW
            hours_per_year: Horas de operação por ano
            electricity_cost: Custo da eletricidade ($/kWh)
        """
        energy_annual = power_kW * hours_per_year  # kWh/ano
        cost_annual = energy_annual * electricity_cost  # $/ano
        cost_monthly = cost_annual / 12
        cost_daily = cost_annual / 365
        
        return {
            'energia_anual_kWh': energy_annual,
            'custo_anual': cost_annual,
            'custo_mensal': cost_monthly,
            'custo_diário': cost_daily
        }

class PumpCharacteristics:
    """Curvas características de bombas"""
    
    def __init__(self, H_shutoff: float, Q_max: float):
        """
        Args:
            H_shutoff: Altura com vazão zero (m)
            Q_max: Vazão com altura zero (m³/s)
        """
        self.H0 = H_shutoff
        self.Qmax = Q_max
        
    def head_curve(self, Q: float) -> float:
        """Curva H(Q) - aproximação parabólica"""
        return self.H0 * (1 - (Q / self.Qmax)**2)
    
    def efficiency_curve(self, Q: float) -> float:
        """Curva de eficiência - aproximação parabólica"""
        # Eficiência máxima em ~60% da vazão máxima
        Q_bep = 0.6 * self.Qmax
        eta_max = 0.85
        
        # Curva parabólica com pico em Q_bep
        if Q <= 0 or Q >= self.Qmax:
            return 0.3
        
        return eta_max * (1 - ((Q - Q_bep) / Q_bep)**2 * 0.5)
    
    def power_curve(self, Q: float, rho: float = 1000, g: float = 9.81) -> float:
        """Potência requerida"""
        H = self.head_curve(Q)
        eta = self.efficiency_curve(Q)
        
        if eta < 0.01:
            eta = 0.3
        
        return (rho * g * Q * H) / eta
    
    def operating_point(self, system_curve_func, Q_range: np.ndarray) -> dict:
        """Encontra ponto de operação (interseção com curva do sistema)"""
        H_pump = np.array([self.head_curve(Q) for Q in Q_range])
        H_system = system_curve_func(Q_range)
        
        # Encontrar interseção
        idx = np.argmin(np.abs(H_pump - H_system))
        
        return {
            'Q_operação': Q_range[idx],
            'H_operação': H_pump[idx],
            'eficiência': self.efficiency_curve(Q_range[idx])
        }
