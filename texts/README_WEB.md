# 🌐 APLICAÇÃO WEB - Sistema Hidrotérmico

## 🎯 O QUE É ISSO?

Uma **aplicação web completa e interativa** para análise de sistemas hidrotérmicos!

Sem precisar do Lovable - tudo feito do zero com:
- ✅ **Backend:** FastAPI (Python)
- ✅ **Frontend:** HTML/CSS/JavaScript puro
- ✅ **Gráficos:** Plotly.js (interativos!)
- ✅ **Design:** Moderno e responsivo

---

## 🚀 COMO INICIAR

### Método 1: Script Automático (Recomendado)

```bash
./start_web.sh
```

Isso vai:
1. Instalar dependências automaticamente
2. Iniciar o servidor
3. Abrir em `http://localhost:8000`

### Método 2: Manual

```bash
# Instalar dependências
pip install fastapi uvicorn pydantic numpy matplotlib --break-system-packages

# Iniciar servidor
python api_server.py
```

### Método 3: Com Uvicorn diretamente

```bash
uvicorn api_server:app --reload --host 0.0.0.0 --port 8000
```

---

## 📱 COMO USAR

1. **Abra o navegador** em `http://localhost:8000`

2. **Ajuste os parâmetros** usando os sliders:
   - Altura do reservatório
   - Vazão
   - Diâmetro da tubulação
   - Comprimento
   - Material
   - Temperatura

3. **Clique em "CALCULAR AGORA"** 🚀

4. **Veja os resultados** em tempo real:
   - Cards com valores principais
   - Gráficos interativos
   - Análise detalhada
   - Balanço energético

---

## 🎨 FUNCIONALIDADES

### ⚡ Cards Principais
- Potência Elétrica (kW)
- Eficiência Global (%)
- Receita Anual ($)
- Número de Reynolds

### 📊 Abas Interativas

**1. Visão Geral**
- Gráfico de pizza com distribuição de energia

**2. Detalhes**
- Hidrostática completa
- Análise de escoamento
- Dados da turbina
- Transferência de calor
- Manômetros (3 pontos)

**3. Gráficos**
- Diagrama de Moody interativo
- Ponto operacional destacado

**4. Energia**
- Balanço energético completo
- Gráfico de barras
- Análise percentual

---

## 🎯 API ENDPOINTS

### `GET /`
Serve a aplicação web

### `GET /health`
Verifica se API está online
```json
{
  "status": "online",
  "message": "API funcionando!"
}
```

### `POST /api/analyze`
Analisa sistema completo

**Request:**
```json
{
  "altura_reservatorio": 50,
  "diametro_tubulacao": 0.5,
  "comprimento_tubulacao": 200,
  "material": "aço_comercial",
  "vazao": 0.5,
  "temperatura_entrada": 25,
  "temperatura_ambiente": 20
}
```

**Response:**
```json
{
  "resumo": {
    "potencia_eletrica_kw": 188.21,
    "eficiencia_global_pct": 95.04,
    "receita_anual_usd": 197844.06,
    "reynolds": 1273240,
    "regime": "Turbulento"
  },
  "hidrostatica": {...},
  "tubulacao": {...},
  "turbina": {...},
  "termica": {...},
  "energia": {...},
  "manometros": {...}
}
```

### `POST /api/parametric`
Análise paramétrica

### `GET /api/materials`
Lista materiais disponíveis

### `GET /api/moody-data`
Dados para diagrama de Moody

---

## 🛠️ ESTRUTURA DE ARQUIVOS

```
.
├── api_server.py          # Backend FastAPI
├── start_web.sh           # Script de inicialização
├── requirements_web.txt   # Dependências Python
├── static/
│   ├── index.html        # Frontend HTML
│   └── app.js            # JavaScript interativo
└── [módulos Python]
    ├── hydrostatics.py
    ├── fluid_mechanics.py
    ├── thermodynamics.py
    ├── heat_transfer.py
    ├── system_integrated.py
    └── visualization.py
```

---

## 🎨 DESIGN

### Cores do Tema
- 🔵 **Azul:** #0066CC (água/sistema)
- 🟢 **Verde:** #00AA44 (energia/sucesso)
- 🟠 **Laranja:** #FF9500 (atenção)
- 🔴 **Vermelho:** #FF5733 (perdas)
- 🟣 **Roxo:** #667eea (fundo gradiente)

### Responsivo
- ✅ Desktop (1400px+)
- ✅ Tablet (768px-1024px)
- ✅ Mobile (< 768px)

---

## 📊 EXEMPLO DE USO

```javascript
// Fazer requisição via JavaScript
const config = {
  altura_reservatorio: 60,
  vazao: 0.7,
  diametro_tubulacao: 0.6,
  // ...
};

const response = await fetch('http://localhost:8000/api/analyze', {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify(config)
});

const results = await response.json();
console.log(results.resumo.potencia_eletrica_kw);
```

---

## 💡 DICAS

### Performance
- Use valores realistas para melhores resultados
- Vazões muito altas aumentam perdas
- Diâmetros maiores reduzem perdas

### Interpretação
- **Eficiência > 90%:** Excelente!
- **Eficiência 80-90%:** Muito bom
- **Eficiência < 80%:** Verificar parâmetros

### Debugging
Se algo não funcionar:
1. Verifique se a API está rodando
2. Abra o Console do navegador (F12)
3. Veja os erros em vermelho
4. Certifique-se que está em `localhost:8000`

---

## 🔧 CUSTOMIZAÇÃO

### Adicionar Novo Parâmetro

**1. No HTML** (`index.html`):
```html
<div class="control-group">
    <label>
        Meu Parâmetro
        <span class="value-display" id="meu-param-value">10</span>
    </label>
    <input type="range" id="meu-param" min="1" max="100" value="10">
</div>
```

**2. No JavaScript** (`app.js`):
```javascript
// Adicionar ao setupSliders()
{ id: 'meu-param', display: 'meu-param-value', unit: ' unidade' }

// Adicionar ao getConfig()
meu_parametro: parseFloat(document.getElementById('meu-param').value)
```

**3. No Backend** (`api_server.py`):
```python
class SystemConfig(BaseModel):
    # ... outros campos
    meu_parametro: float = 10
```

---

## 🚀 DEPLOY (OPCIONAL)

Para hospedar online:

### Opção 1: Heroku
```bash
# Criar Procfile
echo "web: uvicorn api_server:app --host 0.0.0.0 --port $PORT" > Procfile

# Deploy
heroku create meu-sistema-hidrotermico
git push heroku main
```

### Opção 2: Railway
1. Conectar repositório GitHub
2. Railway detecta FastAPI automaticamente
3. Deploy automático!

### Opção 3: Render
1. Criar novo Web Service
2. Conectar repositório
3. Build: `pip install -r requirements_web.txt`
4. Start: `uvicorn api_server:app --host 0.0.0.0 --port $PORT`

---

## 📈 PRÓXIMAS FEATURES (Ideias)

- [ ] Exportar resultados em PDF
- [ ] Salvar configurações favoritas
- [ ] Comparar múltiplos cenários
- [ ] Animação 3D do reservatório
- [ ] Modo escuro
- [ ] Suporte a múltiplos idiomas
- [ ] Gráfico de otimização automática
- [ ] Login e histórico de análises

---

## 🐛 PROBLEMAS COMUNS

### "API não acessível"
- Verifique se o servidor está rodando
- Confirme a porta 8000 está livre
- Tente `localhost` ao invés de `127.0.0.1`

### "Gráficos não aparecem"
- Certifique-se de ter internet (Plotly.js via CDN)
- Verifique Console do navegador

### "Erro ao calcular"
- Verifique se os módulos Python estão no mesmo diretório
- Confirme que todas as dependências estão instaladas

---

## ✅ VANTAGENS DESTA APLICAÇÃO

✅ **Sem dependências externas** (Lovable, etc)  
✅ **Totalmente customizável**  
✅ **Roda localmente**  
✅ **Fácil de hospedar online**  
✅ **Design profissional**  
✅ **Gráficos interativos**  
✅ **Código limpo e documentado**  
✅ **Responsivo (mobile-friendly)**  

---

## 📞 SUPORTE

Se tiver problemas:
1. Leia este README completamente
2. Verifique o Console do navegador
3. Confirme que a API está rodando
4. Teste os endpoints manualmente

---

## 🎓 PARA SEU PROJETO

Esta aplicação web é **PERFEITA** para apresentar na faculdade porque:

1. 🎨 **Visual impressionante**
2. ⚡ **Funciona em tempo real**
3. 📊 **Gráficos interativos**
4. 💻 **Demonstra habilidades full-stack**
5. 🚀 **Fácil de demonstrar ao vivo**
6. 📱 **Funciona em qualquer dispositivo**

---

**Última atualização:** Novembro 2025

🌊 **Divirta-se analisando sistemas hidrotérmicos!** 💧⚡
