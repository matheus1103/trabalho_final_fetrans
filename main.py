"""
SISTEMA HIDROTÉRMICO INTEGRADO
===============================
Projeto Final - Fenômenos de Transporte / Mecânica dos Fluidos

Este programa realiza análise completa de um sistema hidrotérmico integrando:
- Hidrostática (pressão, forças, empuxo)
- Mecânica dos fluidos (Bernoulli, perdas, escoamento)
- Termodinâmica (trabalho, energia, manômetros)
- Transferência de calor (condução, convecção)

Autor: [Seu Nome]
Data: 2025
"""

import sys
import io

# Configure UTF-8 encoding for console output on Windows
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

import numpy as np
from system_integrated import HydrothermalSystem, create_default_system
from visualization import Visualization

def print_header(text):
    """Imprime cabeçalho formatado"""
    print("\n" + "="*80)
    print(f"  {text}")
    print("="*80)

def print_section(text):
    """Imprime seção formatada"""
    print(f"\n{'─'*80}")
    print(f"  {text}")
    print(f"{'─'*80}")

def print_results_detailed(results):
    """Imprime resultados detalhados da análise"""
    
    print_header("ANÁLISE COMPLETA DO SISTEMA HIDROTÉRMICO")
    
    # 1. RESERVATÓRIO
    print_section("1. ANÁLISE DO RESERVATÓRIO (Hidrostática)")
    
    reservoir = results['reservatório']
    print(f"\n  📊 Pressão no fundo:")
    print(f"     • Hidrostática: {reservoir['pressão_fundo']['hidrostática']/1000:.2f} kPa")
    print(f"     • Absoluta: {reservoir['pressão_fundo']['absoluta']/1000:.2f} kPa")
    print(f"     • Manométrica: {reservoir['pressão_fundo']['manométrica']/1000:.2f} kPa")
    print(f"     • Em atmosferas: {reservoir['pressão_fundo']['em_atm']:.2f} atm")
    
    print(f"\n  🚪 Força na comporta:")
    print(f"     • Força total: {reservoir['força_comporta']['força_total']/1000:.2f} kN")
    print(f"     • Centro de pressão: {reservoir['força_comporta']['centro_pressão']:.2f} m do topo")
    print(f"     • Área da comporta: {reservoir['força_comporta']['área']:.2f} m²")
    
    print(f"\n  🎈 Análise de flutuação (boia):")
    print(f"     • Status: {reservoir['boia']['status']}")
    print(f"     • Peso: {reservoir['boia']['peso']:.2f} N")
    print(f"     • Empuxo: {reservoir['boia']['empuxo']:.2f} N")
    print(f"     • Fração submersa: {reservoir['boia']['fração_submersa']:.1f}%")
    print(f"     • Densidade objeto: {reservoir['boia']['densidade_objeto']:.2f} kg/m³")
    
    # 2. TUBULAÇÃO
    print_section("2. ANÁLISE DA TUBULAÇÃO (Mecânica dos Fluidos)")
    
    pipeline = results['tubulação']
    print(f"\n  💨 Escoamento:")
    print(f"     • Vazão: {pipeline['velocidade'] * pipeline['área']:.3f} m³/s")
    print(f"     • Velocidade média: {pipeline['velocidade']:.2f} m/s")
    print(f"     • Área da seção: {pipeline['área']:.4f} m²")
    print(f"     • Número de Reynolds: {pipeline['Reynolds']:.0f}")
    print(f"     • Regime: {pipeline['regime']}")
    
    print(f"\n  📉 Perdas de carga:")
    print(f"     • Fator de atrito (f): {pipeline['perdas']['f']:.5f}")
    print(f"     • Perda distribuída: {pipeline['perdas']['h_major']:.2f} m")
    print(f"     • Perda localizada: {pipeline['perdas']['h_minor']:.2f} m")
    print(f"     • Perda total: {pipeline['perdas']['h_total']:.2f} m")
    print(f"     • Queda de pressão total: {pipeline['perdas']['dp_total']/1000:.2f} kPa")
    
    print(f"\n  ⚡ Equação de Bernoulli:")
    ber = pipeline['bernoulli']
    print(f"     • Energia no ponto 1 (H₁): {ber['H1']:.2f} m")
    print(f"     • Energia no ponto 2 (H₂): {ber['H2']:.2f} m")
    print(f"     • H₂ calculado: {ber['H2_calculado']:.2f} m")
    print(f"     • Erro: {ber['erro']:.4f} m")
    
    # 3. TURBINA
    print_section("3. ANÁLISE DA TURBINA (Termodinâmica)")
    
    turbine = results['turbina']
    print(f"\n  ⚙️ Potências:")
    print(f"     • Altura disponível: {turbine['altura_disponível']:.2f} m")
    print(f"     • Potência hidráulica: {turbine['potência']['potência_hidráulica']/1000:.2f} kW")
    print(f"     • Potência no eixo: {turbine['potência']['potência_eixo']/1000:.2f} kW")
    print(f"     • Potência elétrica: {turbine['potência']['potência_elétrica']/1000:.2f} kW")
    print(f"     • Eficiência da turbina: {turbine['potência']['eficiência']*100:.1f}%")
    
    print(f"\n  💰 Análise econômica:")
    eco = turbine['economia']
    print(f"     • Energia anual: {eco['energia_anual_kWh']:,.0f} kWh/ano")
    print(f"     • Receita anual estimada: ${eco['custo_anual']:,.2f}/ano")
    print(f"     • Receita mensal: ${eco['custo_mensal']:,.2f}/mês")
    print(f"     • Receita diária: ${eco['custo_diário']:,.2f}/dia")
    
    # 4. TRANSFERÊNCIA DE CALOR
    print_section("4. ANÁLISE TÉRMICA (Transferência de Calor)")
    
    thermal = results['transferência_calor']
    ht = thermal['perda_calor_tubulação']
    print(f"\n  🌡️ Transferência de calor:")
    print(f"     • Perda de calor: {ht['perda_calor']:.2f} W")
    print(f"     • Coef. convecção interno (h_i): {ht['h_interno']:.2f} W/(m².K)")
    print(f"     • Coef. convecção externo (h_e): {ht['h_externo']:.2f} W/(m².K)")
    print(f"     • Resistência térmica total: {ht['R_total']:.4f} K/W")
    
    print(f"\n  🔬 Números adimensionais:")
    print(f"     • Reynolds interno: {ht['Re']:.0f}")
    print(f"     • Prandtl: {ht['Pr']:.3f}")
    print(f"     • Nusselt interno: {ht['Nu_interno']:.2f}")
    print(f"     • Nusselt externo: {ht['Nu_externo']:.2f}")
    
    print(f"\n  🌡️ Temperaturas:")
    print(f"     • Temperatura entrada: {thermal['variação_temperatura']:.3f}°C")
    print(f"     • Temperatura saída: {thermal['temperatura_saída']:.3f}°C")
    print(f"     • Variação de temperatura: {abs(thermal['variação_temperatura']):.3f}°C")
    
    # 5. INSTRUMENTAÇÃO
    print_section("5. INSTRUMENTAÇÃO (Manômetros)")
    
    instr = results['instrumentação']
    print(f"\n  📏 Manômetro na entrada:")
    print(f"     • Posição: z = {instr['manômetro_entrada']['posição']:.1f} m")
    print(f"     • Pressão absoluta: {instr['manômetro_entrada']['pressão_absoluta']/1000:.2f} kPa")
    print(f"     • Pressão manométrica: {instr['manômetro_entrada']['pressão_manométrica']/1000:.2f} kPa")
    
    print(f"\n  📏 Manômetro no meio:")
    print(f"     • Posição: z = {instr['manômetro_meio']['posição']:.1f} m")
    print(f"     • Pressão manométrica: {instr['manômetro_meio']['pressão_manométrica']/1000:.2f} kPa")
    
    print(f"\n  📏 Manômetro na saída:")
    print(f"     • Posição: z = {instr['manômetro_saída']['posição']:.1f} m")
    print(f"     • Pressão manométrica: {instr['manômetro_saída']['pressão_manométrica']:.2f} kPa (atmosfera)")
    
    # 6. BALANÇO DE ENERGIA
    print_section("6. BALANÇO DE ENERGIA GLOBAL (Conservação)")
    
    energy = results['balanço_energia']
    print(f"\n  ⚡ Análise energética:")
    print(f"     • Energia potencial disponível: {energy['energia_potencial']/1000:.2f} kW")
    print(f"     • Energia útil (turbina): {energy['energia_útil']/1000:.2f} kW")
    print(f"     • Perdas por atrito: {energy['perdas_atrito']/1000:.2f} kW")
    print(f"     • Perdas térmicas: {energy['perdas_térmicas']/1000:.2f} kW")
    print(f"     • Eficiência global: {energy['eficiência_global']*100:.2f}%")
    
    print(f"\n  📊 Distribuição de energia:")
    dist = energy['distribuição']
    print(f"     • Energia útil: {dist['útil_%']:.1f}%")
    print(f"     • Perdas por atrito: {dist['atrito_%']:.1f}%")
    print(f"     • Perdas térmicas: {dist['térmica_%']:.1f}%")
    
    print("\n" + "="*80)

def parametric_analysis(base_config):
    """Análise paramétrica - varia parâmetros e analisa efeitos"""
    
    print_header("ANÁLISE PARAMÉTRICA")
    
    # 1. Variar vazão
    print_section("Efeito da Vazão na Potência e Eficiência")
    
    Q_values = np.linspace(0.2, 1.0, 9)
    results_Q = []
    
    for Q in Q_values:
        config = base_config.copy()
        config['vazão'] = Q
        system = HydrothermalSystem(config)
        result = system.complete_analysis()
        
        P_elec = result['turbina']['potência']['potência_elétrica'] / 1000  # kW
        eta = result['balanço_energia']['eficiência_global'] * 100
        h_loss = result['tubulação']['perdas']['h_total']
        
        results_Q.append({
            'Q': Q,
            'P': P_elec,
            'eta': eta,
            'h_loss': h_loss
        })
        
        print(f"  Q = {Q:.2f} m³/s  →  P = {P_elec:.1f} kW  |  η = {eta:.1f}%  |  h_loss = {h_loss:.2f} m")
    
    # 2. Variar diâmetro
    print_section("Efeito do Diâmetro nas Perdas e Velocidade")
    
    D_values = np.linspace(0.3, 0.8, 6)
    
    for D in D_values:
        config = base_config.copy()
        config['diâmetro_tubulação'] = D
        system = HydrothermalSystem(config)
        result = system.complete_analysis()
        
        v = result['tubulação']['velocidade']
        Re = result['tubulação']['Reynolds']
        h_loss = result['tubulação']['perdas']['h_total']
        
        print(f"  D = {D:.2f} m  →  v = {v:.2f} m/s  |  Re = {Re:.0f}  |  h_loss = {h_loss:.2f} m")
    
    # 3. Variar altura
    print_section("Efeito da Altura do Reservatório na Potência")
    
    H_values = [30, 40, 50, 60, 70]
    
    for H in H_values:
        config = base_config.copy()
        config['altura_reservatório'] = H
        system = HydrothermalSystem(config)
        result = system.complete_analysis()
        
        P_elec = result['turbina']['potência']['potência_elétrica'] / 1000
        revenue = result['turbina']['economia']['custo_anual']
        
        print(f"  H = {H:2d} m  →  P = {P_elec:.1f} kW  |  Receita anual = ${revenue:,.0f}")
    
    print("\n" + "="*80)

def main():
    """Função principal"""
    
    print("""
    ╔══════════════════════════════════════════════════════════════════════╗
    ║                                                                      ║
    ║         SISTEMA HIDROTÉRMICO INTEGRADO                              ║
    ║         Projeto Final - Fenômenos de Transporte                     ║
    ║                                                                      ║
    ║  Análise completa de mini-hidrelétrica com:                         ║
    ║  • Hidrostática e Empuxo                                            ║
    ║  • Mecânica dos Fluidos (Bernoulli, Perdas)                         ║
    ║  • Termodinâmica (Trabalho, Energia, Manômetros)                    ║
    ║  • Transferência de Calor (Condução, Convecção)                     ║
    ║                                                                      ║
    ╚══════════════════════════════════════════════════════════════════════╝
    """)
    
    # Criar sistema com configuração padrão
    print("\n🔧 Inicializando sistema com configuração padrão...")
    system = create_default_system()
    
    # Análise completa
    print("📊 Realizando análise completa...")
    results = system.complete_analysis()
    
    # Imprimir resultados detalhados
    print_results_detailed(results)
    
    # Análise paramétrica
    base_config = {
        'altura_reservatório': 50,
        'diâmetro_tubulação': 0.5,
        'comprimento_tubulação': 200,
        'material': 'aço_comercial',
        'vazão': 0.5,
        'temperatura_entrada': 25,
        'temperatura_ambiente': 20
    }
    
    parametric_analysis(base_config)
    
    # Gerar visualizações
    print_header("GERANDO VISUALIZAÇÕES")
    print("\n📊 Criando gráficos e figuras...")
    
    viz = Visualization(system)
    viz.create_all_plots()
    
    print("""
    ╔══════════════════════════════════════════════════════════════════════╗
    ║                                                                      ║
    ║  ✅ ANÁLISE COMPLETA FINALIZADA COM SUCESSO!                         ║
    ║                                                                      ║
    ║  📁 Arquivos gerados:                                                ║
    ║     • fig1_reservoir_3d.png       - Reservatório 3D                  ║
    ║     • fig2_moody.png              - Diagrama de Moody                ║
    ║     • fig3_velocity_profiles.png  - Perfis de velocidade             ║
    ║     • fig4_energy_lines.png       - Linhas de energia                ║
    ║     • fig5_system_schematic.png   - Esquema do sistema               ║
    ║                                                                      ║
    ║  💡 Conceitos aplicados:                                             ║
    ║     ✓ Hidrostática (pressão, forças, empuxo)                         ║
    ║     ✓ Bernoulli e perdas de carga                                    ║
    ║     ✓ Escoamento em dutos (Reynolds, Moody)                          ║
    ║     ✓ Volume de controle                                             ║
    ║     ✓ Trabalho e energia (turbinas)                                  ║
    ║     ✓ Manômetros e medidas                                           ║
    ║     ✓ Transferência de calor                                         ║
    ║     ✓ Conservação de massa e energia                                 ║
    ║                                                                      ║
    ╚══════════════════════════════════════════════════════════════════════╝
    """)

if __name__ == "__main__":
    main()
