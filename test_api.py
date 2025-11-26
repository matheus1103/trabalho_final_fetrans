"""
Script de teste rápido da API
"""

import sys
from pathlib import Path

# Adicionar diretório do projeto ao path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from system_integrated import HydrothermalSystem

print("🧪 Testando módulos do sistema...")

try:
    # Testar criação do sistema
    config = {
        'altura_reservatório': 50,
        'diâmetro_tubulação': 0.5,
        'comprimento_tubulação': 200,
        'material': 'aço_comercial',
        'vazão': 0.5,
        'temperatura_entrada': 25,
        'temperatura_ambiente': 20
    }
    
    system = HydrothermalSystem(config)
    print("✅ Sistema criado com sucesso")
    
    # Testar análise
    results = system.complete_analysis()
    print("✅ Análise completa executada")
    
    # Verificar resultados
    potencia = results['turbina']['potência']['potência_elétrica'] / 1000
    eficiencia = results['balanço_energia']['eficiência_global'] * 100
    
    print(f"\n📊 Resultados do teste:")
    print(f"   Potência: {potencia:.2f} kW")
    print(f"   Eficiência: {eficiencia:.2f}%")
    
    print("\n✅ TODOS OS TESTES PASSARAM!")
    print("🚀 A API está pronta para ser iniciada!")
    
except Exception as e:
    print(f"\n❌ ERRO: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
