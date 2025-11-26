# 🎓 GUIA DE USO DO PROJETO
## Sistema Hidrotérmico Integrado

---

## 📦 O QUE FOI ENTREGUE

### Arquivos Python (Código-fonte)
1. **hydrostatics.py** - Módulo de hidrostática
2. **fluid_mechanics.py** - Módulo de mecânica dos fluidos  
3. **thermodynamics.py** - Módulo de termodinâmica
4. **heat_transfer.py** - Módulo de transferência de calor
5. **system_integrated.py** - Sistema integrado
6. **visualization.py** - Geração de gráficos
7. **main.py** - Programa principal
8. **generate_report.py** - Gerador de relatório PDF

### Documentação
- **README.md** - Documentação principal
- **GUIA_DE_USO.md** - Este arquivo
- **Relatorio_Tecnico.pdf** - Relatório técnico completo

### Visualizações
- **fig1_reservoir_3d.png** - Reservatório 3D
- **fig2_moody.png** - Diagrama de Moody
- **fig3_velocity_profiles.png** - Perfis de velocidade
- **fig4_energy_lines.png** - Linhas de energia
- **fig5_system_schematic.png** - Esquema do sistema

---

## 🚀 COMO EXECUTAR

### Passo 1: Instalar Dependências

```bash
pip install numpy matplotlib scipy
```

### Passo 2: Executar Análise Completa

```bash
python main.py
```

Isso irá:
- ✅ Analisar o sistema completo
- ✅ Imprimir resultados detalhados
- ✅ Fazer análise paramétrica
- ✅ Gerar todas as visualizações

### Passo 3: Gerar Relatório PDF (opcional)

```bash
pip install reportlab
python generate_report.py
```

---

## 🔧 COMO MODIFICAR PARÂMETROS

Edite o arquivo **main.py** na seção de configuração:

```python
base_config = {
    'altura_reservatório': 50,      # Altere aqui (metros)
    'diâmetro_tubulação': 0.5,      # Altere aqui (metros)
    'comprimento_tubulação': 200,   # Altere aqui (metros)
    'material': 'aço_comercial',    # Opções: ver ROUGHNESS em fluid_mechanics.py
    'vazão': 0.5,                   # Altere aqui (m³/s)
    'temperatura_entrada': 25,      # Altere aqui (°C)
    'temperatura_ambiente': 20      # Altere aqui (°C)
}
```

---

## 📊 USAR MÓDULOS INDIVIDUALMENTE

### Exemplo 1: Apenas Hidrostática

```python
from hydrostatics import HydrostaticAnalysis, WATER

hydro = HydrostaticAnalysis(WATER)

# Calcular pressão a 10m
p = hydro.pressure(10)
print(f"Pressão: {p['manométrica']/1000:.2f} kPa")

# Força em comporta
force = hydro.force_on_vertical_wall(height=5, width=3)
print(f"Força: {force['força_total']/1000:.2f} kN")

# Empuxo
buoyancy = hydro.buoyancy(volume=0.5)
print(f"Empuxo: {buoyancy['empuxo']:.2f} N")
```

### Exemplo 2: Análise de Escoamento

```python
from fluid_mechanics import FluidMechanics
from hydrostatics import WATER

fm = FluidMechanics(WATER)

# Calcular Reynolds
Re = fm.reynolds_number(velocity=2.5, diameter=0.5)
print(f"Reynolds: {Re:.0f}")

# Regime de escoamento
regime = fm.flow_regime(Re)
print(f"Regime: {regime}")

# Fator de atrito
f = fm.friction_factor(Re, roughness=0.000045, diameter=0.5)
print(f"Fator de atrito: {f:.5f}")

# Queda de pressão
dp = fm.pressure_drop(
    velocity=2.5,
    length=200,
    diameter=0.5,
    roughness=0.000045
)
print(f"Perda total: {dp['h_total']:.2f} m")
```

### Exemplo 3: Potência de Turbina

```python
from thermodynamics import Thermodynamics
from hydrostatics import WATER

thermo = Thermodynamics(WATER)

# Calcular potência
power = thermo.turbine_power(
    volume_flow=0.5,    # m³/s
    head=47.5,          # m
    efficiency=0.85
)

print(f"Potência hidráulica: {power['potência_hidráulica']/1000:.2f} kW")
print(f"Potência elétrica: {power['potência_elétrica']/1000:.2f} kW")

# Análise econômica
eco = thermo.economic_analysis(
    power_kW=power['potência_elétrica']/1000,
    hours_per_year=7000,
    electricity_cost=0.15
)

print(f"Receita anual: ${eco['custo_anual']:,.2f}")
```

---

## 📈 ANÁLISE PARAMÉTRICA CUSTOMIZADA

Para fazer sua própria análise paramétrica, use este template:

```python
from system_integrated import HydrothermalSystem
import numpy as np

# Configuração base
base_config = {
    'altura_reservatório': 50,
    'diâmetro_tubulação': 0.5,
    'comprimento_tubulação': 200,
    'material': 'aço_comercial',
    'vazão': 0.5,
    'temperatura_entrada': 25,
    'temperatura_ambiente': 20
}

# Variar um parâmetro
vazoes = np.linspace(0.2, 1.0, 10)

for Q in vazoes:
    config = base_config.copy()
    config['vazão'] = Q
    
    system = HydrothermalSystem(config)
    results = system.complete_analysis()
    
    P = results['turbina']['potência']['potência_elétrica'] / 1000
    eta = results['balanço_energia']['eficiência_global'] * 100
    
    print(f"Q = {Q:.2f} m³/s  →  P = {P:.1f} kW  |  η = {eta:.1f}%")
```

---

## 🎨 GERAR VISUALIZAÇÕES ESPECÍFICAS

```python
from system_integrated import create_default_system
from visualization import Visualization

# Criar sistema
system = create_default_system()

# Criar visualizador
viz = Visualization(system)

# Gerar plots individuais
viz.plot_reservoir_3d(save_path='meu_reservatorio.png')
viz.plot_moody_diagram(save_path='meu_moody.png')
viz.plot_velocity_profiles(save_path='meus_perfis.png')
viz.plot_energy_lines(save_path='minhas_linhas.png')
viz.plot_system_schematic(save_path='meu_esquema.png')

# Ou gerar todos de uma vez
viz.create_all_plots()
```

---

## 📝 ESTRUTURA DOS RESULTADOS

Quando você executar `system.complete_analysis()`, receberá um dicionário com:

```python
results = {
    'reservatório': {
        'pressão_fundo': {...},
        'força_comporta': {...},
        'boia': {...}
    },
    'tubulação': {
        'velocidade': float,
        'Reynolds': float,
        'regime': str,
        'perdas': {...},
        'bernoulli': {...}
    },
    'turbina': {
        'potência': {...},
        'economia': {...}
    },
    'transferência_calor': {
        'perda_calor_tubulação': {...},
        'temperatura_saída': float
    },
    'instrumentação': {
        'manômetro_entrada': {...},
        'manômetro_meio': {...},
        'manômetro_saída': {...}
    },
    'balanço_energia': {
        'energia_potencial': float,
        'energia_útil': float,
        'perdas_atrito': float,
        'perdas_térmicas': float,
        'eficiência_global': float,
        'distribuição': {...}
    }
}
```

---

## 🎯 CONCEITOS COBERTOS POR MÓDULO

### hydrostatics.py
✅ Pressão hidrostática  
✅ Forças em superfícies  
✅ Centro de pressão  
✅ Empuxo e flutuação  

### fluid_mechanics.py
✅ Número de Reynolds  
✅ Fator de atrito  
✅ Diagrama de Moody  
✅ Perdas de carga  
✅ Equação de Bernoulli  
✅ Perfis de velocidade  

### thermodynamics.py
✅ Trabalho de turbinas  
✅ Trabalho de bombas  
✅ Manômetros  
✅ Balanço de energia  
✅ Conservação de massa  

### heat_transfer.py
✅ Condução  
✅ Convecção  
✅ Números adimensionais (Re, Pr, Nu, Gr, Ra)  
✅ Coeficientes h  
✅ Resistência térmica  

---

## 💡 DICAS DE USO

1. **Para apresentação:**
   - Use as figuras geradas
   - Mostre o relatório PDF
   - Execute o main.py ao vivo para demonstrar

2. **Para relatório:**
   - Copie resultados do terminal
   - Use as tabelas do PDF
   - Inclua as visualizações

3. **Para expandir:**
   - Adicione mais componentes em system_integrated.py
   - Crie novos plots em visualization.py
   - Implemente novos casos em main.py

4. **Para otimizar:**
   - Use a análise paramétrica
   - Varie múltiplos parâmetros
   - Encontre ponto ótimo

---

## 🐛 SOLUÇÃO DE PROBLEMAS

### Erro de importação
```bash
pip install numpy matplotlib scipy --break-system-packages
```

### Figuras não aparecem
- Verifique se matplotlib está instalado
- Use `save_path` nos métodos de plot
- Confirme que o diretório existe

### Valores estranhos
- Verifique unidades (m, kg, s, Pa)
- Confirme parâmetros físicos realistas
- Revise configuração do sistema

---

## 📧 INFORMAÇÕES FINAIS

**Projeto:** Sistema Hidrotérmico Integrado  
**Disciplina:** Fenômenos de Transporte  
**Nível:** Graduação em Engenharia  
**Complexidade:** Alta  
**Conceitos:** 100% do conteúdo programático  

**Este projeto é completo e pronto para uso!** 🎉

---

Última atualização: Novembro 2025
