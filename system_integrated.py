"""
Sistema Hidrotérmico Integrado
===============================
Análise completa de mini-hidrelétrica com aspectos fluidodinâmicos e térmicos.

Este módulo integra:
- Hidrostática (reservatório, comporta, empuxo)
- Mecânica dos fluidos (Bernoulli, perdas de carga)
- Termodinâmica (trabalho, energia, manômetros)
- Transferência de calor (trocadores, tubulações)
"""

import numpy as np
from hydrostatics import HydrostaticAnalysis, WATER
from fluid_mechanics import FluidMechanics, ROUGHNESS, K_VALUES
from thermodynamics import Thermodynamics, PumpCharacteristics
from heat_transfer import HeatTransfer

class HydrothermalSystem:
    """Sistema hidrotérmico integrado completo"""
    
    def __init__(self, config: dict):
        """
        Inicializa o sistema
        
        Args:
            config: Dicionário com configuração do sistema
        """
        self.config = config
        self.fluid = WATER
        
        # Inicializar módulos
        self.hydro = HydrostaticAnalysis(self.fluid)
        self.fluid_mech = FluidMechanics(self.fluid)
        self.thermo = Thermodynamics(self.fluid)
        self.heat = HeatTransfer(self.fluid)
        
        # Extrair parâmetros
        self.H_reservoir = config.get('altura_reservatório', 50)  # m
        self.D_pipe = config.get('diâmetro_tubulação', 0.5)  # m
        self.L_pipe = config.get('comprimento_tubulação', 200)  # m
        self.roughness = ROUGHNESS[config.get('material', 'aço_comercial')] / 1000  # m
        self.Q = config.get('vazão', 0.5)  # m³/s
        self.T_inlet = config.get('temperatura_entrada', 25)  # °C
        self.T_ambient = config.get('temperatura_ambiente', 20)  # °C
        
    def analyze_reservoir(self) -> dict:
        """Análise do reservatório (hidrostática)"""
        results = {}
        
        # Pressão no fundo do reservatório
        p_bottom = self.hydro.pressure(self.H_reservoir)
        results['pressão_fundo'] = p_bottom
        
        # Força na comporta (assumindo 5m altura x 3m largura)
        comporta_h = min(5, self.H_reservoir)
        comporta_w = 3
        force = self.hydro.force_on_vertical_wall(comporta_h, comporta_w)
        results['força_comporta'] = force
        
        # Análise de boia flutuante
        boia_mass = 50  # kg
        boia_volume = 0.1  # m³
        float_analysis = self.hydro.floating_equilibrium(boia_mass, boia_volume)
        results['boia'] = float_analysis
        
        return results
    
    def analyze_pipeline(self) -> dict:
        """Análise da tubulação (perdas de carga, Bernoulli)"""
        results = {}
        
        # Velocidade do fluido
        A = np.pi * (self.D_pipe / 2)**2
        v = self.Q / A
        results['velocidade'] = v
        results['área'] = A
        
        # Número de Reynolds e regime
        Re = self.fluid_mech.reynolds_number(v, self.D_pipe)
        regime = self.fluid_mech.flow_regime(Re)
        results['Reynolds'] = Re
        results['regime'] = regime
        
        # Perdas de carga
        K_total = K_VALUES['entrada_brusca'] + 2 * K_VALUES['cotovelo_90']
        losses = self.fluid_mech.pressure_drop(v, self.L_pipe, self.D_pipe,
                                               self.roughness, K_total)
        results['perdas'] = losses
        
        # Aplicação de Bernoulli
        # Ponto 1: Superfície do reservatório
        point1 = {
            'z': self.H_reservoir,
            'p': 101325,  # atm
            'v': 0  # Velocidade desprezível
        }
        
        # Ponto 2: Saída da tubulação (antes da turbina)
        point2 = {
            'z': 0,
            'p': 101325,  # atm
            'v': v
        }
        
        bernoulli = self.fluid_mech.bernoulli_equation(point1, point2, 
                                                       h_loss=losses['h_total'])
        results['bernoulli'] = bernoulli
        
        return results
    
    def analyze_turbine(self) -> dict:
        """Análise da turbina (trabalho, potência)"""
        results = {}
        
        # Altura disponível para turbina
        pipeline = self.analyze_pipeline()
        H_available = self.H_reservoir - pipeline['perdas']['h_total']
        
        # Potência da turbina
        turbine = self.thermo.turbine_power(self.Q, H_available, efficiency=0.85)
        results['potência'] = turbine
        results['altura_disponível'] = H_available
        
        # Análise econômica
        hours_per_year = 24 * 365 * 0.8  # 80% de disponibilidade
        economics = self.thermo.economic_analysis(
            turbine['potência_elétrica'] / 1000,  # kW
            hours_per_year,
            electricity_cost=0.15  # $/kWh
        )
        results['economia'] = economics
        
        return results
    
    def analyze_heat_transfer(self) -> dict:
        """Análise de transferência de calor"""
        results = {}
        
        pipeline = self.analyze_pipeline()
        v = pipeline['velocidade']
        
        # Perda de calor na tubulação
        heat_loss = self.heat.pipe_heat_loss(
            self.D_pipe, self.L_pipe,
            self.T_inlet, self.T_ambient,
            v, insulation_thickness=0.05
        )
        results['perda_calor_tubulação'] = heat_loss
        
        # Variação de temperatura
        mass_flow = self.fluid.density * self.Q
        delta_T = self.heat.temperature_change_flow(
            mass_flow, heat_loss['perda_calor'], self.L_pipe
        )
        results['variação_temperatura'] = delta_T
        results['temperatura_saída'] = self.T_inlet + delta_T
        
        return results
    
    def analyze_instrumentation(self) -> dict:
        """Análise de instrumentação (manômetros)"""
        results = {}
        
        pipeline = self.analyze_pipeline()
        
        # Manômetro no início da tubulação
        z1 = self.H_reservoir - 5  # 5m abaixo da superfície
        p1 = self.hydro.pressure(5)
        results['manômetro_entrada'] = {
            'posição': z1,
            'pressão_absoluta': p1['absoluta'],
            'pressão_manométrica': p1['manométrica']
        }
        
        # Manômetro no meio da tubulação
        z2 = self.H_reservoir / 2
        # Aplicar Bernoulli para encontrar pressão
        h_loss_half = pipeline['perdas']['h_total'] / 2
        p2_gauge = self.fluid.density * 9.81 * (self.H_reservoir / 2 - h_loss_half)
        results['manômetro_meio'] = {
            'posição': z2,
            'pressão_manométrica': p2_gauge
        }
        
        # Manômetro na saída
        results['manômetro_saída'] = {
            'posição': 0,
            'pressão_manométrica': 0  # Saída para atmosfera
        }
        
        return results
    
    def energy_balance_complete(self) -> dict:
        """Balanço de energia completo do sistema"""
        results = {}
        
        reservoir = self.analyze_reservoir()
        pipeline = self.analyze_pipeline()
        turbine = self.analyze_turbine()
        heat_xfer = self.analyze_heat_transfer()
        
        # Energia potencial disponível
        E_potential = self.fluid.density * self.Q * 9.81 * self.H_reservoir
        
        # Perdas por atrito
        E_friction = self.fluid.density * self.Q * 9.81 * pipeline['perdas']['h_total']
        
        # Perdas térmicas
        E_heat_loss = heat_xfer['perda_calor_tubulação']['perda_calor']
        
        # Energia útil (turbina)
        E_useful = turbine['potência']['potência_hidráulica']
        
        # Eficiência global
        eta_total = E_useful / E_potential
        
        results['energia_potencial'] = E_potential
        results['perdas_atrito'] = E_friction
        results['perdas_térmicas'] = E_heat_loss
        results['energia_útil'] = E_useful
        results['eficiência_global'] = eta_total
        
        # Distribuição percentual
        total = E_potential
        results['distribuição'] = {
            'útil_%': (E_useful / total) * 100,
            'atrito_%': (E_friction / total) * 100,
            'térmica_%': (E_heat_loss / total) * 100
        }
        
        return results
    
    def complete_analysis(self) -> dict:
        """Análise completa do sistema"""
        return {
            'reservatório': self.analyze_reservoir(),
            'tubulação': self.analyze_pipeline(),
            'turbina': self.analyze_turbine(),
            'transferência_calor': self.analyze_heat_transfer(),
            'instrumentação': self.analyze_instrumentation(),
            'balanço_energia': self.energy_balance_complete()
        }

def create_default_system():
    """Cria sistema com configuração padrão"""
    config = {
        'altura_reservatório': 50,  # m
        'diâmetro_tubulação': 0.5,  # m
        'comprimento_tubulação': 200,  # m
        'material': 'aço_comercial',
        'vazão': 0.5,  # m³/s
        'temperatura_entrada': 25,  # °C
        'temperatura_ambiente': 20  # °C
    }
    
    return HydrothermalSystem(config)

if __name__ == "__main__":
    # Teste do sistema
    system = create_default_system()
    results = system.complete_analysis()
    
    print("="*70)
    print("ANÁLISE COMPLETA DO SISTEMA HIDROTÉRMICO")
    print("="*70)
    
    print("\n1. RESERVATÓRIO:")
    print(f"   Pressão no fundo: {results['reservatório']['pressão_fundo']['manométrica']/1000:.2f} kPa")
    print(f"   Força na comporta: {results['reservatório']['força_comporta']['força_total']/1000:.2f} kN")
    
    print("\n2. TUBULAÇÃO:")
    print(f"   Reynolds: {results['tubulação']['Reynolds']:.0f} ({results['tubulação']['regime']})")
    print(f"   Perda de carga total: {results['tubulação']['perdas']['h_total']:.2f} m")
    
    print("\n3. TURBINA:")
    print(f"   Potência elétrica: {results['turbina']['potência']['potência_elétrica']/1000:.2f} kW")
    print(f"   Receita anual estimada: ${results['turbina']['economia']['custo_anual']:,.2f}")
    
    print("\n4. BALANÇO DE ENERGIA:")
    print(f"   Eficiência global: {results['balanço_energia']['eficiência_global']*100:.1f}%")
    print(f"   Energia útil: {results['balanço_energia']['distribuição']['útil_%']:.1f}%")
    print(f"   Perdas por atrito: {results['balanço_energia']['distribuição']['atrito_%']:.1f}%")
