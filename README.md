# 🧮 Super Calculadora Interface Gráfica em Python

![Python](https://img.shields.io/badge/python-3.12+-blue.svg)
![CustomTkinter](https://img.shields.io/badge/UI-CustomTkinter-darkblue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

Uma calculadora desktop moderna com interface gráfica (GUI) desenvolvida em Python utilizando a biblioteca **CustomTkinter**. O projeto evoluiu de uma ferramenta de terminal simples para um aplicativo completo, contando com suporte a múltiplos operadores sequenciais, um **sistema de histórico persistente** e **instalação automática de dependências**.

---

## 🚀 Funcionalidades Completas

* **Instalação Inteligente (Auto-Installer):** Esqueça o `pip install`. O script verifica automaticamente se o CustomTkinter está instalado; caso não esteja, ele faz o download e a instalação em segundo plano antes de abrir a calculadora.
* **Interface Visual Moderna (GUI):** Visual minimalista em modo escuro nativo com botões categorizados por cores para melhorar a usabilidade.
* **Suporte a Múltiplos Operadores:** Capaz de processar expressões matemáticas com mais de uma operação de uma só vez (ex: `10 + 5 X 2 ÷ 4`), respeitando a ordem e precedência real dos operadores.
* **Histórico Persistente (Salvar e Carregar):** Todas as operações bem-sucedidas são gravadas no arquivo local `Historico.json`. Ao clicar no botão de histórico, uma janela secundária deslizante (`CTkScrollableFrame`) é aberta exibindo as últimas contas de baixo para cima.
* **Botões de Controle Avançado:**
    * `⌫`: Apaga o último caractere digitado de forma dinâmica.
    * `C`: Limpa completamente o painel de exibição.
    * `+/-`: Altera o sinal da expressão atual, permitindo lidar facilmente com números negativos.
* **Prevenção de Falhas (Crash Protection):** Toda a interpretação matemática é protegida contra divisões por zero ou erros de sintaxe. Caso ocorra uma inconsistência, a calculadora exibe a palavra `"Erro"` no painel e zera o estado de forma segura na próxima digitação.

---

## 🛠️ Controles e Operadores

| Botão | Operação / Função | Exemplo de Uso |
| :---: | :--- | :--- |
| `+` | Soma | `12 + 8` |
| `-` | Subtração | `45 - 15` |
| `X` | Multiplicação | `7 X 6` |
| `÷` | Divisão | `100 ÷ 4` |
| `%` | Resto da Divisão (Módulo) | `10 % 3` |
| `+/-` | Inversão de Sinal | Transforma `5` em `-5` |
| `⌫` | Backspace | Apaga o último caractere digitado |
| `C` | Clear | Limpa todo o display |
| `📜 Histórico` | Abrir Histórico | Abre uma nova janela com o banco de dados das contas |

---

## 💻 Destaques do Código

Além da validação e cálculo via `eval()`, o projeto agora conta com um importador seguro que prepara o ambiente automaticamente para qualquer usuário:

```python
# Tenta importar o customtkinter, se não conseguir, baixa e instala sozinho!
try:
    import customtkinter as ctk
except ImportError:
    print("CustomTkinter não encontrado! Baixando e instalando automaticamente...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "customtkinter"])
    import customtkinter as ctk
```

---

## 📦 Como Executar o Projeto

O projeto agora é totalmente **Plug and Play**. Você só precisa ter o Python instalado na sua máquina!

**1. Clone este repositório:**
```bash
git clone https://github.com/DevLuizOliveira/calculadora-em-python.git
```

**2. Navegue até a pasta:**
```bash
cd calculadora-em-python
```

**3. Rode o programa:**
```bash
python calculadora.py
```
*(Se for a sua primeira vez rodando, aguarde alguns segundos enquanto o programa configura a interface gráfica para você!)*

---

## 👤 Autor
Desenvolvido por **Luiz Oliveira**.

Se tiver sugestões de melhorias visuais ou novas funções para o banco de dados, sinta-se à vontade para abrir uma issue ou mandar uma mensagem!