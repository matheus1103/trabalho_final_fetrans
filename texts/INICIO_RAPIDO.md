# 🚀 INÍCIO RÁPIDO - Aplicação Web

## ⚡ EM 3 PASSOS

### 1️⃣ Abra o Terminal

```bash
cd /caminho/para/pasta/do/projeto
```

### 2️⃣ Execute

```bash
./start_web.sh
```

**OU** (se não funcionar):

```bash
bash start_web.sh
```

### 3️⃣ Acesse

Abra seu navegador em:
```
http://localhost:8000
```

---

## 🎯 ISSO É TUDO!

A aplicação vai:
- ✅ Instalar dependências automaticamente
- ✅ Iniciar o servidor
- ✅ Estar pronta para usar!

---

## 🎨 O QUE VOCÊ VAI VER

```
┌──────────────────────────────────────────┐
│  🌊 SISTEMA HIDROTÉRMICO INTEGRADO      │
├──────────────────────────────────────────┤
│                                          │
│  ⚙️ Controles (Sliders)                 │
│  ━━━━━━━━━━━━━━━━━━━━                   │
│  Altura: [========○====] 50m           │
│  Vazão:  [====○========] 0.5 m³/s      │
│                                          │
│  [🚀 CALCULAR AGORA]                    │
│                                          │
│  📊 RESULTADOS                           │
│  ━━━━━━━━━━━━━━━━━━━━                   │
│  ⚡ Potência: 188.21 kW                 │
│  🎯 Eficiência: 95.04%                  │
│  💰 Receita: $197,844/ano               │
│  🌊 Reynolds: 1,273,240                 │
│                                          │
│  [Gráficos Interativos]                 │
│                                          │
└──────────────────────────────────────────┘
```

---

## 💡 COMO USAR

1. **Ajuste os sliders** para mudar parâmetros
2. **Clique em "CALCULAR"**
3. **Veja os resultados** atualizarem em tempo real
4. **Explore as abas:**
   - 📈 Visão Geral
   - 🔍 Detalhes
   - 📊 Gráficos
   - ⚡ Energia

---

## 🐛 SE ALGO DER ERRADO

### Problema: "API não acessível"

**Solução 1:**
```bash
# Terminal 1 - Iniciar servidor manualmente
python api_server.py
```

**Solução 2:**
```bash
# Instalar dependências
pip install fastapi uvicorn pydantic numpy matplotlib --break-system-packages

# Iniciar servidor
python api_server.py
```

### Problema: "Porta 8000 já em uso"

```bash
# Matar processo na porta 8000
lsof -ti:8000 | xargs kill -9

# Tentar novamente
./start_web.sh
```

### Problema: "Módulo não encontrado"

```bash
# Certifique-se de estar no diretório correto
ls -la

# Deve mostrar:
# - api_server.py
# - hydrostatics.py
# - fluid_mechanics.py
# - etc.
```

---

## 📱 COMPATIBILIDADE

✅ **Desktop** - Chrome, Firefox, Safari, Edge  
✅ **Tablet** - iPad, Android Tablets  
✅ **Mobile** - iPhone, Android (responsivo)  

---

## 🎓 PARA APRESENTAÇÃO

**Dica 1:** Abra em tela cheia (F11)  
**Dica 2:** Prepare 2-3 configurações interessantes  
**Dica 3:** Mostre diferentes materiais de tubulação  
**Dica 4:** Compare vazões altas vs baixas  

---

## 🌟 RECURSOS DA APLICAÇÃO

### Funcionalidades Implementadas

✅ **Sliders interativos** para todos os parâmetros  
✅ **Cálculos em tempo real**  
✅ **4 cards principais** com métricas-chave  
✅ **Gráficos interativos** com Plotly.js  
✅ **4 abas** de análise diferentes  
✅ **Design moderno** e profissional  
✅ **Responsivo** (funciona em mobile)  
✅ **Animações suaves**  

### Análises Disponíveis

📊 **Hidrostática**
- Pressão no fundo
- Força na comporta
- Empuxo e flutuação

🌊 **Escoamento**
- Número de Reynolds
- Regime de escoamento
- Fator de atrito
- Perdas de carga

⚡ **Turbina**
- Potências (hidráulica, eixo, elétrica)
- Eficiência
- Receita estimada

🌡️ **Térmica**
- Perda de calor
- Números adimensionais
- Variação de temperatura

📏 **Instrumentação**
- 3 manômetros virtuais
- Pressões em diferentes pontos

💡 **Energia**
- Balanço energético completo
- Distribuição percentual
- Eficiência global

---

## 🔥 ATALHOS ÚTEIS

- `Ctrl+R` → Recarregar página
- `F11` → Tela cheia
- `F12` → Console do desenvolvedor
- `Ctrl+C` → Parar servidor (no terminal)

---

## 📞 COMANDOS ÚTEIS

```bash
# Ver se servidor está rodando
ps aux | grep api_server

# Parar servidor
pkill -f api_server

# Ver logs em tempo real
tail -f /var/log/servidor.log

# Testar API manualmente
curl http://localhost:8000/health
```

---

## 🎯 CHECKLIST ANTES DE APRESENTAR

- [ ] Servidor está rodando
- [ ] Página abre no navegador
- [ ] Sliders funcionam
- [ ] Botão calcular responde
- [ ] Gráficos aparecem
- [ ] Todas as abas funcionam
- [ ] Testou com diferentes valores

---

## ✨ PRONTO!

Sua aplicação web está **100% funcional** e **pronta para impressionar**! 🚀

**Última atualização:** Novembro 2025
