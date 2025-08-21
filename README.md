# Projeto de Demonstração da CLI do Gemini

Este é um projeto simples para demonstrar o poder da [CLI do Gemini](https://github.com/google-gemini/gemini-cli), um assistente de IA de linha de comando.

O projeto contém um pequeno script em Python (`main.py`) com um bug. O desafio é usar a CLI do Gemini para identificar e corrigir esse bug de forma automática.

# O problema

O script `main.py` tem um bug na função `is_even(number)`. Ela deveria verificar se um número é par, mas está fazendo a verificação errada.

Para ver o erro, execute o arquivo:

```bash  python main.py

Como usar a CLI do Gemini para corrigir o problema

1. Pré-requisitos
Certifique-se de ter o Node.js instalado, versão 18 ou superior.

2. Instalação da CLI do Gemini
Instale a ferramenta usando o npm (gerenciador de pacotes do Node.js):

Bash npm install -g @google/gemini-cli

npm install -g @google/gemini-cli
3. Autenticação
Escolha uma das opções para autenticar a CLI do Gemini:

Opção A: Login via OAuth (recomendado)

Bash gemini auth login

gemini auth login
Siga as instruções no navegador.

Opção B: Usando uma Chave de API
Defina a sua chave de API como uma variável de ambiente:

Bash # No Windows (Prompt de Comando)
set GEMINI_API_KEY="SUA_CHAVE_AQUI"

# No Linux/macOS (Terminal)
export GEMINI_API_KEY="SUA_CHAVE_AQUI"

# No Windows (Prompt de Comando)
set GEMINI_API_KEY="SUA_CHAVE_AQUI"

# No Linux/macOS (Terminal)
export GEMINI_API_KEY="SUA_CHAVE_AQUI"
4. Corrija o bug com o Gemini
Com a CLI instalada e autenticada, use-a para analisar o arquivo e corrigir o bug:

Bash gemini "Find and fix the bug in main.py that causes the is_even function to fail."

gemini "Find and fix the bug in main.py that causes the is_even function to fail."
O Gemini irá identificar o erro, propor a correção na linha 6 (number % 2 == 0) e pedir a sua aprovação para editar o arquivo main.py automaticamente.

Resultado
Execute o script novamente para ver o resultado corrigido:

Bash python main.py

python main.py
O resultado agora deve estar correto!

Este é apenas um exemplo simples de como a CLI do Gemini pode ser usada para automação de tarefas, tornando o fluxo de trabalho de desenvolvimento mais eficiente.