# Automação de Processos (RPA) - Desafio RPA Challenge

[![Python Version](https://img.shields.io/badge/python-3.10%20%2C%203.11%20%2C%203.12-blue.svg)](https://www.python.org/)
[![Playwright](https://img.shields.io/badge/framework-Playwright-green.svg)](https://playwright.dev/python/)
[![Pandas](https://img.shields.io/badge/library-Pandas-orange.svg)](https://pandas.pydata.org/)
[![Poetry](https://img.shields.io/badge/package__manager-Poetry-blueviolet.svg)](https://python-poetry.org/)

Solução de **RPA (Robotic Process Automation)** desenvolvida em Python para resolver o famoso desafio global [RPA Challenge](http://www.rpachallenge.com/). O projeto demonstra a aplicação prática de engenharia de software na automação web resiliente, lidando com interfaces dinâmicas que alteram suas estruturas a cada interação.

---

## 🎯 O Desafio

O objetivo do *RPA Challenge* é extrair dados de uma planilha Excel estruturada (contendo informações como Nome, Sobrenome, Empresa, Cargo, Endereço, E-mail e Telefone) e inseri-los em um formulário web ao longo de 10 rodadas.

### O obstáculo real:
A cada clique no botão **Submit**, os campos do formulário **mudam de posição física na tela e alternam seus IDs no HTML**. Se o robô tentar localizar os campos por seletores estáticos tradicionais (como posição ou IDs estáticos), ele falhará imediatamente.

---

## 🛠️ Tecnologias e Ferramentas

O projeto foi construído utilizando as melhores práticas do mercado de desenvolvimento Python:

* **[Python](https://www.python.org/):** Linguagem base para construção dos scripts.
* **[Playwright (Sync API)](https://playwright.dev/python/):** Framework moderno e de alta performance da Microsoft para automação de navegadores. Escolhido por sua resiliência nativa com *auto-waiting*, o que elimina a necessidade de esperas manuais arbitrárias (`time.sleep`).
* **[Pandas](https://pandas.pydata.org/):** Utilizado para a manipulação eficiente do arquivo de dados, abrindo a planilha Excel e permitindo a iteração otimizada linha por linha através do método `.iterrows()`.
* **[Poetry](https://python-poetry.org/):** Gerenciador de dependências e ambientes virtuais determinístico, garantindo o isolamento correto do escopo do projeto (`.venv` local).

---

## ⚙️ Arquitetura e Boas Práticas Implementadas

1.  **Seletores CSS Avançados baseados em Atributos Estáveis:** Como os IDs e classes do formulário mudam de forma dinâmica, o robô localiza os elementos inspecionando o atributo estável `ng-reflect-name`, garantindo 100% de precisão independentemente de onde o campo surja na tela:
    ```python
    page.fill("[ng-reflect-name='labelFirstName']", str(name))
    ```
2.  **Higienização de Dados (Data Cleaning):** Uso de `.str.strip()` nas colunas extraídas pelo Pandas para prevenir erros de digitação e remover espaços invisíveis nas pontas dos cabeçalhos do arquivo Excel original.
3.  **Tipagem Segura:** Conversão explícita de tipos flutuantes/inteiros nativos do Pandas para strings (`str()`) antes do preenchimento da interface web, blindando o script contra exceções de tipo no Playwright.

## 🚀 Como Executar o Projeto
### Pré-requisitos
- Python 3.10 ou superior.
- Poetry instalado no sistema.

### Passo a Passo
1.  Clonar repositório na máquina local: https://github.com/gustavofontanabertoldi/python_rpa_automation.git

2.  Garantir que a planilha challenge.xlsx se encontra na diretoria correta configurada no código (ex: src/rpa_teste/challenge.xlsx).

3.  Instalar o ambiente virtual e as dependências geridas pelo Poetry:
```
1. poetry install

2. poetry run playwright install

3. poetry run python src/rpa_teste/main.py
```

## 📝 Licença
Este projeto foi desenvolvido estritamente para fins de estudo, consolidação de fundamentos em Engenharia de Software e composição de portfólio.

Desenvolvido por Gustavo Fontana Bertoldi