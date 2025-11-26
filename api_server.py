"""
API FastAPI para Sistema Hidrotérmico
======================================
Backend completo com todos os endpoints necessários
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import Optional
import numpy as np
from pathlib import Path
from system_integrated import HydrothermalSystem
from visualization import Visualization
import json

app = FastAPI(
    title="Sistema Hidrotérmico API",
    description="API para análise completa de sistemas hidrotérmicos",
    version="1.0.0"
)

# CORS - permitir requisições do frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Diretório base do projeto
BASE_DIR = Path(__file__).resolve().parent

# Servir arquivos estáticos (frontend) - usando diretório atual
app.mount("/static", StaticFiles(directory=str(BASE_DIR)), name="static")

# Modelos de dados
class SystemConfig(BaseModel):
    altura_reservatorio: float = 50
    diametro_tubulacao: float = 0.5
    comprimento_tubulacao: float = 200
    material: str = "aço_comercial"
    vazao: float = 0.5
    temperatura_entrada: float = 25
    temperatura_ambiente: float = 20

class ParametricConfig(BaseModel):
    parameter: str  # 'altura', 'vazao', 'diametro'
    min_value: float
    max_value: float
    num_points: int = 10
    base_config: SystemConfig

# Rota raiz - serve o frontend
@app.get("/")
async def root():
    return FileResponse(str(BASE_DIR / "index.html"))

@app.get("/health")
async def health_check():
    """Verifica se API está funcionando"""
    return {
        "status": "online",
        "message": "API Sistema Hidrotérmico funcionando!"
    }

@app.post("/api/analyze")
async def analyze_system(config: SystemConfig):
    """
    Analisa sistema completo e retorna todos os resultados
    """
    try:
        # Criar sistema
        system = HydrothermalSystem({
            'altura_reservatório': config.altura_reservatorio,
            'diâmetro_tubulação': config.diametro_tubulacao,
            'comprimento_tubulação': config.comprimento_tubulacao,
            'material': config.material,
            'vazão': config.vazao,
            'temperatura_entrada': config.temperatura_entrada,
            'temperatura_ambiente': config.temperatura_ambiente
        })
        
        # Análise completa
        results = system.complete_analysis()
        
        # Formatar resultados para JSON
        response = {
            # Resumo principal
            "resumo": {
                "potencia_eletrica_kw": round(results['turbina']['potência']['potência_elétrica'] / 1000, 2),
                "eficiencia_global_pct": round(results['balanço_energia']['eficiência_global'] * 100, 2),
                "receita_anual_usd": round(results['turbina']['economia']['custo_anual'], 2),
                "receita_mensal_usd": round(results['turbina']['economia']['custo_mensal'], 2),
                "reynolds": int(results['tubulação']['Reynolds']),
                "regime": results['tubulação']['regime']
            },
            
            # Hidrostática
            "hidrostatica": {
                "pressao_fundo_kpa": round(results['reservatório']['pressão_fundo']['manométrica'] / 1000, 2),
                "pressao_absoluta_kpa": round(results['reservatório']['pressão_fundo']['absoluta'] / 1000, 2),
                "forca_comporta_kn": round(results['reservatório']['força_comporta']['força_total'] / 1000, 2),
                "centro_pressao_m": round(results['reservatório']['força_comporta']['centro_pressão'], 2),
                "empuxo_boia_n": round(results['reservatório']['boia']['empuxo'], 2),
                "status_boia": results['reservatório']['boia']['status']
            },
            
            # Tubulação
            "tubulacao": {
                "velocidade_ms": round(results['tubulação']['velocidade'], 2),
                "reynolds": int(results['tubulação']['Reynolds']),
                "regime": results['tubulação']['regime'],
                "fator_atrito": round(results['tubulação']['perdas']['f'], 5),
                "perda_distribuida_m": round(results['tubulação']['perdas']['h_major'], 2),
                "perda_localizada_m": round(results['tubulação']['perdas']['h_minor'], 2),
                "perda_total_m": round(results['tubulação']['perdas']['h_total'], 2),
                "queda_pressao_kpa": round(results['tubulação']['perdas']['dp_total'] / 1000, 2)
            },
            
            # Turbina
            "turbina": {
                "altura_disponivel_m": round(results['turbina']['altura_disponível'], 2),
                "potencia_hidraulica_kw": round(results['turbina']['potência']['potência_hidráulica'] / 1000, 2),
                "potencia_eixo_kw": round(results['turbina']['potência']['potência_eixo'] / 1000, 2),
                "potencia_eletrica_kw": round(results['turbina']['potência']['potência_elétrica'] / 1000, 2),
                "eficiencia_pct": round(results['turbina']['potência']['eficiência'] * 100, 1),
                "energia_anual_kwh": round(results['turbina']['economia']['energia_anual_kWh'], 0)
            },
            
            # Transferência de calor
            "termica": {
                "perda_calor_w": round(results['transferência_calor']['perda_calor_tubulação']['perda_calor'], 2),
                "temperatura_saida_c": round(results['transferência_calor']['temperatura_saída'], 3),
                "variacao_temp_c": round(abs(results['transferência_calor']['variação_temperatura']), 3),
                "h_interno": round(results['transferência_calor']['perda_calor_tubulação']['h_interno'], 2),
                "h_externo": round(results['transferência_calor']['perda_calor_tubulação']['h_externo'], 2),
                "nusselt_interno": round(results['transferência_calor']['perda_calor_tubulação']['Nu_interno'], 2),
                "prandtl": round(results['transferência_calor']['perda_calor_tubulação']['Pr'], 3)
            },
            
            # Balanço energético
            "energia": {
                "potencial_kw": round(results['balanço_energia']['energia_potencial'] / 1000, 2),
                "util_kw": round(results['balanço_energia']['energia_útil'] / 1000, 2),
                "perdas_atrito_kw": round(results['balanço_energia']['perdas_atrito'] / 1000, 2),
                "perdas_termicas_kw": round(results['balanço_energia']['perdas_térmicas'] / 1000, 2),
                "eficiencia_global_pct": round(results['balanço_energia']['eficiência_global'] * 100, 2),
                "distribuicao": {
                    "util_pct": round(results['balanço_energia']['distribuição']['útil_%'], 1),
                    "atrito_pct": round(results['balanço_energia']['distribuição']['atrito_%'], 1),
                    "termica_pct": round(results['balanço_energia']['distribuição']['térmica_%'], 1)
                }
            },
            
            # Instrumentação
            "manometros": {
                "entrada_kpa": round(results['instrumentação']['manômetro_entrada']['pressão_manométrica'] / 1000, 2),
                "meio_kpa": round(results['instrumentação']['manômetro_meio']['pressão_manométrica'] / 1000, 2),
                "saida_kpa": round(results['instrumentação']['manômetro_saída']['pressão_manométrica'] / 1000, 2)
            }
        }
        
        return response
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro na análise: {str(e)}")

@app.post("/api/parametric")
async def parametric_analysis(config: ParametricConfig):
    """
    Análise paramétrica - varia um parâmetro e retorna resultados
    """
    try:
        parameter_map = {
            'altura': 'altura_reservatório',
            'vazao': 'vazão',
            'diametro': 'diâmetro_tubulação'
        }
        
        if config.parameter not in parameter_map:
            raise HTTPException(status_code=400, detail="Parâmetro inválido")
        
        param_key = parameter_map[config.parameter]
        values = np.linspace(config.min_value, config.max_value, config.num_points)
        
        results = []
        
        for value in values:
            # Configurar sistema
            sys_config = config.base_config.dict()
            sys_config[param_key] = float(value)
            
            # Analisar
            system = HydrothermalSystem(sys_config)
            analysis = system.complete_analysis()
            
            # Extrair dados principais
            results.append({
                'value': round(float(value), 3),
                'potencia_kw': round(analysis['turbina']['potência']['potência_elétrica'] / 1000, 2),
                'eficiencia_pct': round(analysis['balanço_energia']['eficiência_global'] * 100, 2),
                'perda_carga_m': round(analysis['tubulação']['perdas']['h_total'], 2),
                'reynolds': int(analysis['tubulação']['Reynolds']),
                'receita_anual': round(analysis['turbina']['economia']['custo_anual'], 2)
            })
        
        return {
            'parameter': config.parameter,
            'results': results
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro na análise paramétrica: {str(e)}")

@app.get("/api/materials")
async def get_materials():
    """Retorna lista de materiais disponíveis"""
    from fluid_mechanics import ROUGHNESS
    return {
        "materials": list(ROUGHNESS.keys()),
        "roughness_values": {k: v for k, v in ROUGHNESS.items()}
    }

@app.get("/api/moody-data")
async def get_moody_data():
    """Gera dados para o diagrama de Moody"""
    try:
        from fluid_mechanics import FluidMechanics
        from hydrostatics import WATER
        
        fm = FluidMechanics(WATER)
        
        # Range de Reynolds
        Re_range = np.logspace(3, 7, 100)
        
        # Rugosidades relativas
        eps_d_values = [0.00001, 0.0001, 0.001, 0.005, 0.01, 0.02, 0.05]
        
        curves = {}
        
        for eps_d in eps_d_values:
            f_values = []
            for Re in Re_range:
                if Re < 2300:
                    f = 64 / Re
                else:
                    f = 0.25 / (np.log10(eps_d/3.7 + 5.74/Re**0.9))**2
                f_values.append(float(f))
            
            curves[f'eps_d_{eps_d}'] = f_values
        
        return {
            'reynolds': Re_range.tolist(),
            'curves': curves
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao gerar dados Moody: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    print("🚀 Iniciando API do Sistema Hidrotérmico...")
    print("📡 Acesse: http://localhost:8000")
    uvicorn.run(app, host="0.0.0.0", port=8000)
