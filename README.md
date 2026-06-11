# 🧮 Super Calculadora Interface Gráfica em Python

![Python](https://img.shields.io/badge/python-3.12+-blue.svg)
![CustomTkinter](https://img.shields.io/badge/UI-CustomTkinter-darkblue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

Uma calculadora desktop moderna com interface gráfica (GUI) desenvolvida em Python utilizando a biblioteca **CustomTkinter**. O projeto evoluiu de uma ferramenta de terminal simples para um aplicativo completo, contando com suporte a múltiplos operadores sequenciais e um **sistema de histórico persistente** salvo em arquivo JSON.

---

## 🚀 Funcionalidades Completas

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

O coração do processamento utiliza uma substituição segura dos caracteres visuais da interface pelos operadores interpretáveis do Python através da função `eval()`, seguida do armazenamento imediato em arquivo estruturado:

```python
# Tratamento de caracteres e avaliação matemática robusta
entradatratada = expressao.replace("÷", "/").replace("X", "*")
resultado = eval(entradatratada)

# Persistência dos dados no histórico JSON
historico = carregar_banco()
historico.append(f"{conta_original} = {res_str}")
salvar_banco(historico)
```

---

## 📦 Como Executar o Projeto

### Pré-requisitos
Além do Python 3.12 instalado, este projeto necessita da biblioteca `customtkinter` para renderizar a interface gráfica.

Instale a dependência via terminal utilizando o pip:
```bash
pip install customtkinter
```

### Passo a Passo

**1. Clone este repositório:**
```bash
git clone [https://github.com/DevLuizOliveira/calculadora-em-python.git](https://github.com/DevLuizOliveira/calculadora-em-python.git)
```

**2. Navegue até a pasta:**
```bash
cd calculadora-em-python
```

**3. Rode o programa:**
```bash
python calculadora.py
```

---

## 👤 Autor
Desenvolvido por **Luiz Oliveira**.

Se tiver sugestões de melhorias visuais ou novas funções para o banco de dados, sinta-se à vontade para abrir uma issue ou mandar uma mensagem!