## ISS Tracker 🛰️
Rastreador da Estação Espacial Internacional em tempo real usando a API da NASA e plotando sua localização em um mapa mundial usando a biblioteca turtle.

## Funcionalidades ✨
- 📍 Rastreamento em tempo real da ISS
- 👨‍🚀 Listagem de astronautas atualmente a bordo
- 🗺️ Visualização interativa em mapa mundi
- ⚡ Cálculo de velocidade em km/h
- 📍 Identificação do país/oceano sobrevoo
- 📊 Logging completo de operações
- ⚠️ Tratamento robusto de erros

## Requisitos
- Python 3.7+
- pip (Gerenciador de Pacotes do Python)

## Instalação

1. Clone o repositório:
```bash
git clone https://github.com/pedromelo99/iss-tracker.git 
cd iss-tracker
```

2. Instale as dependências:
```bash
pip install -r requirements.txt
```

**Nota**: O turtle é parte da biblioteca padrão do Python.

## Uso
Execute o script a partir de um terminal:
```bash
python main.py
```

### Controles
- **Ctrl+C uma vez**: Pausa o rastreamento
- **Ctrl+C duas vezes**: Encerra a aplicação

### Arquivos Gerados
- `iss_tracker.log` - Log detalhado de operações

## Melhorias Implementadas 🚀

### Correções de Bugs
✅ Corrigido typo `prevlan` → `prev_lat`  
✅ Corrigido user_agent de Nominatim ("http" → "iss-tracker-app")

### Tratamento de Erros
✅ Try/except em todas as requisições de API  
✅ Tratamento de timeout em requisições  
✅ Validação de JSON  
✅ Recuperação automática em caso de erro

### Logging
✅ Sistema de logging com arquivo e console  
✅ Diferentes níveis (INFO, DEBUG, WARNING, ERROR)  
✅ Timestamps em todas as mensagens

### Código
✅ Docstrings em todas as funções  
✅ Nomes de variáveis mais descritivos  
✅ PEP 8 compliance melhorado  
✅ Cache de localizações para melhor performance

### Arquivo requirements.txt
✅ Arquivo criado para facilitar instalação de dependências

## Estrutura do Projeto
```
iss-tracker/
├── main.py                 # Script principal
├── requirements.txt        # Dependências do projeto
├── README.md              # Este arquivo
├── map.gif                # Mapa mundi (deve estar presente)
├── iss.gif                # Ícone da ISS (deve estar presente)
├── iss_tracker.log        # Log gerado durante execução
└── LICENSE
```

## API Utilizada
- [Open Notify API](http://open-notify.org/) - Dados de posição e astronautas da ISS
- [Nominatim (OpenStreetMap)](https://nominatim.org/) - Geolocalização

## Contribuições 🤝
Se deseja contribuir com código, faça um pull request!  
Se tem uma ideia, abra uma issue!

## Licença
Veja o arquivo LICENSE para detalhes.
