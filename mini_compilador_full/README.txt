Projeto mini_compilador_full

Antes de executar o projeto, é necessário ter instalado:

- Python 3.9+
- VS Code ou qualquer editor compatível (Opcional) 
- Git, caso deseje versionar o código (Opcional) 

Para verificar se o Python está instalado:
- python --version
- python3 --version
----------------------------------------------------------------------

1 - Clonar ou baixar o projeto

Opção 1 — Clonar via Git
git clone https://github.com/seu-usuario/mini_compilador_full.git
cd mini_compilador_full

Opção 2 — Baixar ZIP

Clique em Code → Download ZIP
Extraia o conteúdo em uma pasta local (ex.: C:\Users\<seu_nome>\Downloads\mini_compilador_full)
Acesse essa pasta pelo terminal: cd C:\Users\<seu_nome>\Downloads\mini_compilador_full
----------------------------------------------------------------------

2 - Estrutura do projeto

mini_compilador_full/
│
├── lexer.py              # Analisador léxico
├── parser_ll1.py         # Parser recursivo descendente (LL(1))
├── parser_bottomup.py    # Parser ascendente (shunting-yard)
├── semantic.py           # Verificação de tipos e análise semântica
├── codegen.py            # Geração de código intermediário (3AC)
├── ast_nodes.py          # Estruturas de dados da AST
├── main.py               # Execução principal (interativa)
│
├── tests/                # Testes automatizados
│   └── test_all.py
│
└── reports/              # Relatórios parciais e final em Markdown
----------------------------------------------------------------------

3 - Rodando o compilador interativo:

- python main.py

O sistema exibirá:
Mini Compilador — Interativo 🧠
Digite expressões ou blocos de código; exemplo:
  a = 3 + 4 * 2; b = a / (5 - 2); a + b
Digite 'sair' para encerrar.

Agora digite uma expressão, por exemplo:
a = 3 + 4 * 2; b = a / (5 - 2); a + b + 1

O programa mostrará:

- Tokens reconhecidos
- AST (LL(1)) e AST (Bottom-Up)
- Tabela de símbolos
- Código intermediário (3-address code)

Para sair: Digite "sair"
----------------------------------------------------------------------

4 - Rodando os testes automatizados:

Para garantir que tudo está funcionando corretamente, execute:
- python -m unittest discover -s tests

O resultado esperado:

......
----------------------------------------------------------------------
Ran 6 tests in 0.0s
OK

Esses testes validam:

- Reconhecimento léxico
- Parsing LL(1)
- Parsing Bottom-Up
- Análise semântica (incluindo erros)
- Geração de código intermediário



