// app.js - Frontend JavaScript para Sistema Hidrotérmico

const API_URL = 'http://localhost:8000';

// Dados globais
let currentResults = null;

// Atualizar displays dos sliders
function setupSliders() {
    const sliders = [
        { id: 'altura', display: 'altura-value', unit: ' m' },
        { id: 'vazao', display: 'vazao-value', unit: ' m³/s', decimals: 2 },
        { id: 'diametro', display: 'diametro-value', unit: ' m', decimals: 2 },
        { id: 'comprimento', display: 'comprimento-value', unit: ' m' },
        { id: 'temperatura', display: 'temp-value', unit: '°C' }
    ];

    sliders.forEach(slider => {
        const input = document.getElementById(slider.id);
        const display = document.getElementById(slider.display);
        
        input.addEventListener('input', (e) => {
            const value = parseFloat(e.target.value);
            const formatted = slider.decimals 
                ? value.toFixed(slider.decimals) 
                : value;
            display.textContent = formatted + slider.unit;
        });
    });
}

// Coletar configuração do formulário
function getConfig() {
    return {
        altura_reservatorio: parseFloat(document.getElementById('altura').value),
        diametro_tubulacao: parseFloat(document.getElementById('diametro').value),
        comprimento_tubulacao: parseFloat(document.getElementById('comprimento').value),
        material: document.getElementById('material').value,
        vazao: parseFloat(document.getElementById('vazao').value),
        temperatura_entrada: parseFloat(document.getElementById('temperatura').value),
        temperatura_ambiente: 20
    };
}

// Mostrar loading
function showLoading(show) {
    document.getElementById('loading').classList.toggle('active', show);
    document.getElementById('calcular-btn').disabled = show;
}

// Mostrar alert
function showAlert(message, type = 'success') {
    const alertsDiv = document.getElementById('alerts');
    const alertClass = type === 'success' ? 'alert-success' : 'alert-error';
    
    alertsDiv.innerHTML = `<div class="alert ${alertClass}">${message}</div>`;
    
    setTimeout(() => {
        alertsDiv.innerHTML = '';
    }, 5000);
}

// Função principal de análise
async function analisarSistema() {
    try {
        showLoading(true);
        
        const config = getConfig();
        
        const response = await fetch(`${API_URL}/api/analyze`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(config)
        });

        if (!response.ok) {
            throw new Error('Erro na análise');
        }

        const results = await response.json();
        currentResults = results;
        
        // Atualizar interface
        updateMainResults(results);
        updateDetailsTab(results);
        updateChartsTab(results);
        updateEnergyTab(results);
        
        // Mostrar resultados
        document.getElementById('results-main').style.display = 'block';
        
        showAlert('✅ Análise concluída com sucesso!', 'success');
        
    } catch (error) {
        console.error('Erro:', error);
        showAlert('❌ Erro ao calcular sistema. Verifique se a API está rodando.', 'error');
    } finally {
        showLoading(false);
    }
}

// Atualizar cards principais
function updateMainResults(results) {
    const resumo = results.resumo;
    
    document.getElementById('potencia-value').textContent = resumo.potencia_eletrica_kw.toFixed(2);
    document.getElementById('eficiencia-value').textContent = resumo.eficiencia_global_pct.toFixed(1);
    document.getElementById('receita-value').textContent = '$' + resumo.receita_anual_usd.toLocaleString('pt-BR');
    document.getElementById('reynolds-value').textContent = resumo.reynolds.toLocaleString('pt-BR');
    
    // Badge do regime
    const regime = resumo.regime;
    let badgeClass = 'success';
    if (regime === 'Transição') badgeClass = 'warning';
    if (regime === 'Laminar') badgeClass = 'danger';
    
    document.getElementById('regime-badge').innerHTML = 
        `<span class="badge ${badgeClass}">${regime}</span>`;
    
    // Gráfico de distribuição de energia
    const energiaDist = results.energia.distribuicao;
    
    const data = [{
        values: [energiaDist.util_pct, energiaDist.atrito_pct, energiaDist.termica_pct],
        labels: ['Energia Útil', 'Perdas por Atrito', 'Perdas Térmicas'],
        type: 'pie',
        marker: {
            colors: ['#00AA44', '#FF9500', '#FF5733']
        },
        textinfo: 'label+percent',
        textposition: 'outside',
        hoverinfo: 'label+percent+value'
    }];
    
    const layout = {
        height: 400,
        showlegend: true,
        legend: {
            orientation: 'h',
            y: -0.1
        }
    };
    
    Plotly.newPlot('chart-energia-dist', data, layout, {responsive: true});
}

// Atualizar tab de detalhes
function updateDetailsTab(results) {
    const html = `
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 20px;">
            <div>
                <h4 style="color: #0066CC; margin-bottom: 15px;">💧 Hidrostática</h4>
                <table style="width: 100%; border-collapse: collapse;">
                    <tr style="border-bottom: 1px solid #ddd;">
                        <td style="padding: 10px;">Pressão no fundo</td>
                        <td style="padding: 10px; text-align: right;"><strong>${results.hidrostatica.pressao_fundo_kpa.toFixed(2)} kPa</strong></td>
                    </tr>
                    <tr style="border-bottom: 1px solid #ddd;">
                        <td style="padding: 10px;">Força na comporta</td>
                        <td style="padding: 10px; text-align: right;"><strong>${results.hidrostatica.forca_comporta_kn.toFixed(2)} kN</strong></td>
                    </tr>
                    <tr style="border-bottom: 1px solid #ddd;">
                        <td style="padding: 10px;">Empuxo na boia</td>
                        <td style="padding: 10px; text-align: right;"><strong>${results.hidrostatica.empuxo_boia_n.toFixed(2)} N</strong></td>
                    </tr>
                    <tr>
                        <td style="padding: 10px;">Status da boia</td>
                        <td style="padding: 10px; text-align: right;"><strong>${results.hidrostatica.status_boia}</strong></td>
                    </tr>
                </table>
            </div>
            
            <div>
                <h4 style="color: #0066CC; margin-bottom: 15px;">🌊 Escoamento</h4>
                <table style="width: 100%; border-collapse: collapse;">
                    <tr style="border-bottom: 1px solid #ddd;">
                        <td style="padding: 10px;">Velocidade</td>
                        <td style="padding: 10px; text-align: right;"><strong>${results.tubulacao.velocidade_ms.toFixed(2)} m/s</strong></td>
                    </tr>
                    <tr style="border-bottom: 1px solid #ddd;">
                        <td style="padding: 10px;">Fator de atrito (f)</td>
                        <td style="padding: 10px; text-align: right;"><strong>${results.tubulacao.fator_atrito.toFixed(5)}</strong></td>
                    </tr>
                    <tr style="border-bottom: 1px solid #ddd;">
                        <td style="padding: 10px;">Perda total</td>
                        <td style="padding: 10px; text-align: right;"><strong>${results.tubulacao.perda_total_m.toFixed(2)} m</strong></td>
                    </tr>
                    <tr>
                        <td style="padding: 10px;">Queda de pressão</td>
                        <td style="padding: 10px; text-align: right;"><strong>${results.tubulacao.queda_pressao_kpa.toFixed(2)} kPa</strong></td>
                    </tr>
                </table>
            </div>
            
            <div>
                <h4 style="color: #0066CC; margin-bottom: 15px;">⚡ Turbina</h4>
                <table style="width: 100%; border-collapse: collapse;">
                    <tr style="border-bottom: 1px solid #ddd;">
                        <td style="padding: 10px;">Altura disponível</td>
                        <td style="padding: 10px; text-align: right;"><strong>${results.turbina.altura_disponivel_m.toFixed(2)} m</strong></td>
                    </tr>
                    <tr style="border-bottom: 1px solid #ddd;">
                        <td style="padding: 10px;">Potência hidráulica</td>
                        <td style="padding: 10px; text-align: right;"><strong>${results.turbina.potencia_hidraulica_kw.toFixed(2)} kW</strong></td>
                    </tr>
                    <tr style="border-bottom: 1px solid #ddd;">
                        <td style="padding: 10px;">Potência eixo</td>
                        <td style="padding: 10px; text-align: right;"><strong>${results.turbina.potencia_eixo_kw.toFixed(2)} kW</strong></td>
                    </tr>
                    <tr>
                        <td style="padding: 10px;">Eficiência</td>
                        <td style="padding: 10px; text-align: right;"><strong>${results.turbina.eficiencia_pct.toFixed(1)}%</strong></td>
                    </tr>
                </table>
            </div>
            
            <div>
                <h4 style="color: #0066CC; margin-bottom: 15px;">🌡️ Térmica</h4>
                <table style="width: 100%; border-collapse: collapse;">
                    <tr style="border-bottom: 1px solid #ddd;">
                        <td style="padding: 10px;">Perda de calor</td>
                        <td style="padding: 10px; text-align: right;"><strong>${results.termica.perda_calor_w.toFixed(2)} W</strong></td>
                    </tr>
                    <tr style="border-bottom: 1px solid #ddd;">
                        <td style="padding: 10px;">Variação temperatura</td>
                        <td style="padding: 10px; text-align: right;"><strong>${results.termica.variacao_temp_c.toFixed(3)}°C</strong></td>
                    </tr>
                    <tr style="border-bottom: 1px solid #ddd;">
                        <td style="padding: 10px;">Nusselt interno</td>
                        <td style="padding: 10px; text-align: right;"><strong>${results.termica.nusselt_interno.toFixed(2)}</strong></td>
                    </tr>
                    <tr>
                        <td style="padding: 10px;">Prandtl</td>
                        <td style="padding: 10px; text-align: right;"><strong>${results.termica.prandtl.toFixed(3)}</strong></td>
                    </tr>
                </table>
            </div>
        </div>
        
        <div style="margin-top: 30px;">
            <h4 style="color: #0066CC; margin-bottom: 15px;">📏 Instrumentação (Manômetros)</h4>
            <div style="display: flex; gap: 20px; justify-content: space-around;">
                <div style="text-align: center; padding: 20px; background: #f0f8ff; border-radius: 10px; flex: 1;">
                    <div style="font-size: 2em; margin-bottom: 10px;">📍</div>
                    <div style="font-weight: bold; margin-bottom: 5px;">Entrada</div>
                    <div style="font-size: 1.5em; color: #0066CC;">${results.manometros.entrada_kpa.toFixed(2)} kPa</div>
                </div>
                <div style="text-align: center; padding: 20px; background: #f0f8ff; border-radius: 10px; flex: 1;">
                    <div style="font-size: 2em; margin-bottom: 10px;">📍</div>
                    <div style="font-weight: bold; margin-bottom: 5px;">Meio</div>
                    <div style="font-size: 1.5em; color: #0066CC;">${results.manometros.meio_kpa.toFixed(2)} kPa</div>
                </div>
                <div style="text-align: center; padding: 20px; background: #f0f8ff; border-radius: 10px; flex: 1;">
                    <div style="font-size: 2em; margin-bottom: 10px;">📍</div>
                    <div style="font-weight: bold; margin-bottom: 5px;">Saída</div>
                    <div style="font-size: 1.5em; color: #0066CC;">${results.manometros.saida_kpa.toFixed(2)} kPa</div>
                </div>
            </div>
        </div>
    `;
    
    document.getElementById('detalhes-content').innerHTML = html;
}

// Atualizar tab de gráficos
async function updateChartsTab(results) {
    // Diagrama de Moody (simplificado para este exemplo)
    const Re_current = results.resumo.reynolds;
    const f_current = results.tubulacao.fator_atrito;
    
    // Gerar curva laminar
    const Re_lam = [];
    const f_lam = [];
    for (let i = 100; i <= 2300; i += 100) {
        Re_lam.push(i);
        f_lam.push(64 / i);
    }
    
    // Gerar curvas turbulentas (simplificado)
    const Re_turb = [];
    const f_turb = [];
    for (let i = 4000; i <= 1000000; i *= 1.1) {
        Re_turb.push(i);
        const eps_d = 0.001; // Simplificado
        f_turb.push(0.25 / Math.pow(Math.log10(eps_d/3.7 + 5.74/Math.pow(i, 0.9)), 2));
    }
    
    const data = [
        {
            x: Re_lam,
            y: f_lam,
            type: 'scatter',
            mode: 'lines',
            name: 'Laminar',
            line: { color: 'red', width: 3 }
        },
        {
            x: Re_turb,
            y: f_turb,
            type: 'scatter',
            mode: 'lines',
            name: 'Turbulento',
            line: { color: 'blue', width: 2 }
        },
        {
            x: [Re_current],
            y: [f_current],
            type: 'scatter',
            mode: 'markers',
            name: 'Ponto Operacional',
            marker: { 
                color: 'green', 
                size: 15,
                symbol: 'star'
            }
        }
    ];
    
    const layout = {
        title: 'Diagrama de Moody',
        xaxis: {
            title: 'Número de Reynolds',
            type: 'log',
            gridcolor: '#ddd'
        },
        yaxis: {
            title: 'Fator de Atrito (f)',
            type: 'log',
            gridcolor: '#ddd'
        },
        hovermode: 'closest',
        height: 500
    };
    
    Plotly.newPlot('chart-moody', data, layout, {responsive: true});
}

// Atualizar tab de energia
function updateEnergyTab(results) {
    const energia = results.energia;
    
    // Gráfico de barras empilhadas
    const data = [{
        x: ['Sistema Completo'],
        y: [energia.potencial_kw],
        name: 'Energia Potencial',
        type: 'bar',
        marker: { color: '#0066CC' }
    }, {
        x: ['Sistema Completo'],
        y: [energia.util_kw],
        name: 'Energia Útil',
        type: 'bar',
        marker: { color: '#00AA44' }
    }, {
        x: ['Sistema Completo'],
        y: [energia.perdas_atrito_kw],
        name: 'Perdas Atrito',
        type: 'bar',
        marker: { color: '#FF9500' }
    }, {
        x: ['Sistema Completo'],
        y: [energia.perdas_termicas_kw],
        name: 'Perdas Térmicas',
        type: 'bar',
        marker: { color: '#FF5733' }
    }];
    
    const layout = {
        title: 'Balanço Energético do Sistema',
        yaxis: { title: 'Potência (kW)' },
        barmode: 'group',
        height: 400
    };
    
    Plotly.newPlot('chart-energia', data, layout, {responsive: true});
    
    // Adicionar texto explicativo
    const html = `
        <div style="margin-top: 30px; padding: 20px; background: #f8f9fa; border-radius: 10px;">
            <h4 style="color: #0066CC; margin-bottom: 15px;">📊 Análise do Balanço Energético</h4>
            <p style="margin-bottom: 10px;">
                <strong>Energia Potencial Disponível:</strong> ${energia.potencial_kw.toFixed(2)} kW<br>
                A energia total disponível no reservatório devido à altura da água.
            </p>
            <p style="margin-bottom: 10px;">
                <strong>Energia Útil (Turbina):</strong> ${energia.util_kw.toFixed(2)} kW 
                <span class="badge success">${energia.distribuicao.util_pct.toFixed(1)}%</span><br>
                Energia efetivamente convertida em eletricidade.
            </p>
            <p style="margin-bottom: 10px;">
                <strong>Perdas por Atrito:</strong> ${energia.perdas_atrito_kw.toFixed(2)} kW 
                <span class="badge warning">${energia.distribuicao.atrito_pct.toFixed(1)}%</span><br>
                Energia dissipada devido ao atrito nas tubulações.
            </p>
            <p style="margin-bottom: 10px;">
                <strong>Perdas Térmicas:</strong> ${energia.perdas_termicas_kw.toFixed(2)} kW 
                <span class="badge danger">${energia.distribuicao.termica_pct.toFixed(1)}%</span><br>
                Energia perdida por transferência de calor para o ambiente.
            </p>
            <hr style="margin: 20px 0; border: none; border-top: 2px solid #ddd;">
            <p style="font-size: 1.2em; font-weight: bold; color: #00AA44;">
                ⚡ Eficiência Global: ${energia.eficiencia_global_pct.toFixed(2)}%
            </p>
            <p style="color: #666; font-size: 0.95em;">
                O sistema converte ${energia.eficiencia_global_pct.toFixed(1)}% da energia potencial em eletricidade utilizável.
            </p>
        </div>
    `;
    
    document.getElementById('chart-energia').insertAdjacentHTML('afterend', html);
}

// Trocar tabs
function showTab(tabName) {
    // Desativar todas as tabs
    document.querySelectorAll('.tab').forEach(tab => {
        tab.classList.remove('active');
    });
    document.querySelectorAll('.tab-content').forEach(content => {
        content.classList.remove('active');
    });
    
    // Ativar tab selecionada
    event.target.classList.add('active');
    document.getElementById(`tab-${tabName}`).classList.add('active');
}

// Inicializar quando a página carregar
window.addEventListener('DOMContentLoaded', () => {
    setupSliders();
    
    // Verificar se API está online
    fetch(`${API_URL}/health`)
        .then(response => response.json())
        .then(data => {
            showAlert(`✅ ${data.message}`, 'success');
        })
        .catch(error => {
            showAlert('⚠️ API não está acessível. Certifique-se de iniciar o servidor backend.', 'error');
        });
});
