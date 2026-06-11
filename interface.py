import subprocess
import sys
import json
import os


try:
    import customtkinter as ctk
except ImportError:
    print("CustomTkinter não encontrado! Baixando e instalando automaticamente...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "customtkinter"])
    import customtkinter as ctk

ARQUIVO_BD = "Historico.json"

root = ctk.CTk()
root.geometry("500x700")
root.title("Calculadora")
root.resizable(False, False)

expressao = ""

def carregar_banco():
    if os.path.exists(ARQUIVO_BD):
        try:
            with open(ARQUIVO_BD, "r", encoding="utf-8") as arquivo:
                return json.load(arquivo)
        except (json.JSONDecodeError, OSError):
            return []
    return []

def salvar_banco(dados):
    with open(ARQUIVO_BD, "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, indent=4, ensure_ascii=False)

def clique_botao(valor):
    global expressao

    if expressao == "Erro" and valor != "C":
        expressao = ""

    if valor == "C":
        expressao = ""
    elif valor == "⌫":
        expressao = expressao[:-1]
    elif valor == "=":
        try:
            conta_original = expressao
            entradatratada = expressao.replace("÷", "/").replace("X", "*")
            resultado = eval(entradatratada)

            # Transforma em inteiro se o número for redondo (ex: 5.0 vira 5)
            if isinstance(resultado, float) and resultado.is_integer():
                res_str = str(int(resultado))
            else:
                res_str = str(resultado)

            # Salva no banco de dados
            historico = carregar_banco()
            historico.append(f"{conta_original} = {res_str}")
            salvar_banco(historico)

            expressao = res_str
        except Exception:
            expressao = "Erro"
    elif valor == "+/-":
        if expressao:
            if expressao.startswith("-"):
                expressao = expressao[1:]
            else:
                expressao = "-" + expressao
    else:
        expressao += valor

    label_display.configure(text=expressao)

def abrir_historico():
    janela_historico = ctk.CTkToplevel(root)
    janela_historico.title("Histórico")
    janela_historico.geometry("350x500")
    janela_historico.resizable(False, False)
    janela_historico.lift()
    janela_historico.attributes("-topmost", True)

    titulo = ctk.CTkLabel(
        janela_historico, text="Histórico de Contas", font=("Arial", 18, "bold")
    )
    titulo.pack(pady=15)

    frame_lista = ctk.CTkScrollableFrame(janela_historico, width=300, height=400)
    frame_lista.pack(pady=10, padx=10, fill="both", expand=True)

    historico = carregar_banco()
    # Mostra os itens de baixo para cima (do mais novo para o mais antigo)
    for conta in reversed(historico):
        lbl_conta = ctk.CTkLabel(
            frame_lista, text=conta, font=("Arial", 16), anchor="e"
        )
        lbl_conta.pack(padx=10, pady=6, fill="x")

# --- Interface Gráfica ---
calculadora = ctk.CTkFrame(root, width=400, height=600)
calculadora.pack(pady=20)
calculadora.pack_propagate(False)

painel = ctk.CTkFrame(calculadora, width=360, height=120)
painel.pack(pady=20)
painel.pack_propagate(False)

btn_historico = ctk.CTkButton(
    painel,
    text="📜 Histórico",
    width=90,
    height=25,
    fg_color="gray30",
    hover_color="gray40",
    font=("Arial", 11, "bold"),
    command=abrir_historico,
)
btn_historico.pack(anchor="nw", padx=10, pady=8)

label_display = ctk.CTkLabel(painel, text="", font=("Arial", 32), anchor="e")
label_display.pack(padx=15, fill="both", expand=True)

teclado = ctk.CTkFrame(calculadora, width=360, height=420)
teclado.pack(pady=0)
teclado.grid_propagate(False)

for col in range(4):
    teclado.columnconfigure(col, weight=1)
for row in range(5):
    teclado.rowconfigure(row, weight=1)

botoes = [
    ("C", 0, 0),
    ("%", 0, 1),
    ("⌫", 0, 2),
    ("÷", 0, 3),
    ("7", 1, 0),
    ("8", 1, 1),
    ("9", 1, 2),
    ("X", 1, 3),
    ("4", 2, 0),
    ("5", 2, 1),
    ("6", 2, 2),
    ("-", 2, 3),
    ("1", 3, 0),
    ("2", 3, 1),
    ("3", 3, 2),
    ("+", 3, 3),
    ("+/-", 4, 0),
    ("0", 4, 1),
    (".", 4, 2),
    ("=", 4, 3),
]

for texto, linha, column in botoes:
    if texto in ["÷", "X", "-", "+", "="]:
        cor_botao = "#1f6aa5"
    elif texto in ["C", "+/-", "%", "⌫", "."]:
        cor_botao = "gray30"
    else:
        cor_botao = "gray20"

    btn = ctk.CTkButton(
        teclado,
        text=texto,
        fg_color=cor_botao,
        font=("Arial", 16, "bold"),
        command=lambda t=texto: clique_botao(t),
    )
    btn.grid(row=linha, column=column, padx=4, pady=4, sticky="nsew")

root.mainloop()
