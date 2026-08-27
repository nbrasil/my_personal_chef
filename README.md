
# My Personal Chef 
Um agente de IA que recomenda receitas baseado nos ingredientes que você tem disponível.

## 📋 Descrição
My Personal Chef é um assistente inteligente construído com LangChain e LangGraph que utiliza busca na web para encontrar as receitas mais atualizadas e relevantes baseado nos ingredientes fornecidos pelo usuário.

## 🚀 Funcionalidades
- Busca inteligente de receitas na web
- Agente alimentado por IA (gpt-5-nano)
- Memória de conversação com checkpoint
- Integração com Tavily para busca web
- Interface interativa por linha de comando

## 📦 Requisitos
Python: >= 3.12, < 3.14
Gerenciador de Pacotes: uv (recomendado)

## 🛠️ Instalação
1. Clone o repositório

        git clone <seu-repositorio>
        cd my_personal_chef

2. Configure o ambiente

        uv sync
Ou se estiver usando pip:

        pip install -r requirements.txt


3. Configure as variáveis de ambiente

Crie um arquivo .env na raiz do projeto com as seguintes chaves de API:
- OPENAI_API_KEY=sua_chave_aqui
- TAVILY_API_KEY=sua_chave_aqui
- LANGSMITH_API_KEY=sua_chave_aqui (opcional)
- LANGSMITH_TRACING=true (opcional)
- LANGSMITH_PROJECT=seu_projeto (opcional)

## 🎯 Como Usar


Execute o programa principal:

        python main.py

Então, digite os ingredientes que você tem disponível e o agente encontrará receitas para você:

    Olá! Sou seu agente de chef pessoal.
    Digite os ingredientes que você tem e eu encontrareiuma receita para você.

    User: tenho ovos e arroz

    Agent: Ótimo! Com ovos e arroz dá para fazer um prato delicioso rapidamente. Aqui vão algumas opções simples[...]

📁 Estrutura do Projeto

    my_personal_chef/
    ├── main.py                          # Ponto de entrada da aplicação
    ├── env_utils.py                     # Utilitários para verificação do ambiente
    ├── requirements.txt                 # Dependências do projeto (pip)
    ├── pyproject.toml                   # Configuração do projeto (uv)
    └── src/
        ├── __init__.py
        ├── agent/
        │   ├── __init__.py
        │   └── agent_creator.py         # Criação e configuração do agente
        └── tools/
            ├── __init__.py
            └── web_search.py            # Ferramenta de busca na web


## 🚨 Verificação do Ambiente
Para verificar se o seu ambiente está configurado corretamente:

    uv run python env_utils.py

Ou sem uv:

    python env_utils.py

Isso verificará:

- Versão do Python
- Ambiente virtual ativado
- Dependências instaladas
- Variáveis de ambiente configuradas
- Chaves de API definidas

## 📝 Notas

A conversa é armazenada em memória durante a sessão.

Use Ctrl+C para sair do programa.

## 👤 Autora
Nicolly Brasil