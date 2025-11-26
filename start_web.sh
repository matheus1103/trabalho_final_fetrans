#!/bin/bash

echo "🌊 Sistema Hidrotérmico - Iniciando Aplicação Web..."
echo ""

# Verificar se as dependências estão instaladas
if ! python -c "import fastapi" 2>/dev/null; then
    echo "📦 Instalando dependências..."
    pip install -r requirements_web.txt --break-system-packages
    echo ""
fi

echo "✅ Dependências verificadas!"
echo ""
echo "🚀 Iniciando servidor..."
echo ""
echo "┌─────────────────────────────────────────────────────┐"
echo "│                                                     │"
echo "│  🌐 Acesse a aplicação web em:                     │"
echo "│                                                     │"
echo "│      http://localhost:8000                          │"
echo "│                                                     │"
echo "│  💡 Pressione Ctrl+C para parar o servidor         │"
echo "│                                                     │"
echo "└─────────────────────────────────────────────────────┘"
echo ""

# Iniciar servidor
python api_server.py
