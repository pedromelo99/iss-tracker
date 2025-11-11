# Guia de Desenvolvimento - ISS Tracker

## Melhorias Implementadas

### 1. **Correção de Bugs Críticos** 🐛
- ✅ Corrigido typo `prevlan` → `prev_lat` (linha 68)
- ✅ Corrigido user_agent Nominatim ("http" → "iss-tracker-app")
- ✅ Melhorada tratamento de variáveis de tempo

### 2. **Tratamento Robusto de Erros** 🛡️
Todas as operações de rede agora têm:
```python
try/except urllib.error.URLError
try/except json.JSONDecodeError
try/except KeyError
try/except Exception
```

**Benefícios:**
- Aplicação não trava se API falhar
- Mensagens de erro claras
- Recuperação automática

### 3. **Sistema de Logging** 📊
Implementado logging em múltiplos níveis:
- **INFO**: Eventos importantes
- **DEBUG**: Informações de debug detalhadas
- **WARNING**: Avisos não-críticos
- **ERROR**: Erros que precisam atenção

**Saída para:**
- Console (interativo)
- Arquivo `iss_tracker.log` (histórico)

### 4. **Melhorias de Código** ✨
- Docstrings em todas as funções
- Nomes descritivos (ex: `cal_speed` → `calc_speed`)
- Espaçamento PEP 8
- Cache de localizações para performance

### 5. **Novos Arquivos**
- `requirements.txt` - Gestão de dependências
- `.gitignore` - Controle de versão
- `DEVELOPMENT.md` - Este guia

## Padrões Utilizados

### Função com Docstring
```python
def minha_funcao(parametro):
    """
    Descrição breve.
    
    Args:
        parametro: Descrição do parâmetro
        
    Returns:
        O que retorna
    """
    pass
```

### Tratamento de Erro
```python
try:
    resultado = fazer_algo()
except SpecificError as e:
    logging.error(f"Erro específico: {e}")
except Exception as e:
    logging.error(f"Erro geral: {e}")
```

### Logging
```python
logging.info("Ação completada")
logging.debug("Valor de debug: " + str(valor))
logging.warning("Possível problema")
logging.error("Erro: " + str(erro))
```

## Próximas Melhorias Sugeridas

1. **Async/Await** - Para requisições não-bloqueantes
2. **Configuração em Arquivo** - Settings em `config.yaml`
3. **Testes Unitários** - Com pytest
4. **Dados Históricos** - Salvar dados em SQLite
5. **Interface Gráfica** - Substituir turtle por PyQt5
6. **API REST** - Expor dados via Flask
7. **Docker** - Containerização
8. **CI/CD** - GitHub Actions

## Como Contribuir

1. Faça fork do projeto
2. Crie uma branch: `git checkout -b feature/MinhaFeature`
3. Faça commit: `git commit -m "Add MinhaFeature"`
4. Push: `git push origin feature/MinhaFeature`
5. Abra um Pull Request

## Testes

Para testar localmente:
```bash
# Instalar dependências
pip install -r requirements.txt

# Executar
python main.py
```

Pressione **Ctrl+C** para parar.

## Estrutura do Código

```
main.py
├── Imports e Logging Setup
├── setup() - Inicializa turtle e ISS
├── astronaut_details() - Busca astronautas
├── get_coordinates() - Posição atual ISS
├── haversine() - Cálculo de distância
├── calc_speed() - Velocidade ISS
├── get_location() - País/oceano
└── main() - Loop principal
```

## Variáveis Globais

- `location_cache` - Cache de localizações para evitar requisições repetidas

## Constantes

- `API_URL_ASTROS` = "http://api.open-notify.org/astros.json"
- `API_URL_ISS` = "http://api.open-notify.org/iss-now.json"
- `EARTH_RADIUS` = 6371 km
- `REFRESH_INTERVAL` = 5 segundos

## Troubleshooting

### Erro: "No module named 'geopy'"
```bash
pip install -r requirements.txt
```

### Erro: "iss.gif not found"
Certifique-se que `iss.gif` e `map.gif` estão no diretório raiz

### Conexão lenta
O timeout está em 5 segundos. Aumente se necessário em `get_coordinates()`

## Licença
MIT
