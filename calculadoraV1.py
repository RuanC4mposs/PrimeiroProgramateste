import tkinter as tk


# ==========================================
# Funções de Lógica da Calculadora
# ==========================================

def click_botao(item):
    """Adiciona o número ou operador clicado ao visor."""
    # Pega o que já está escrito no visor
    expressao_atual = visor.get()

    # Limpa o visor e insere a expressão atualizada
    visor.delete(0, tk.END)
    visor.insert(0, str(expressao_atual) + str(item))


def limpar_visor():
    """Apaga todo o conteúdo do visor."""
    visor.delete(0, tk.END)


def calcular_resultado(event=None):
    """Avalia a expressão matemática no visor e mostra o resultado."""
    try:
        expressao = visor.get()
        # A função eval() calcula a string matemática automaticamente
        resultado = str(eval(expressao))

        visor.delete(0, tk.END)
        visor.insert(0, resultado)

    except ZeroDivisionError:
        # Tratamento de erro para divisão por zero
        visor.delete(0, tk.END)
        visor.insert(0, "Erro: Divisão por 0")

    except Exception:
        # Tratamento genérico para erros de sintaxe (ex: 5++5)
        visor.delete(0, tk.END)
        visor.insert(0, "Erro de formato")


# ==========================================
# Configuração da Interface Gráfica (GUI)
# ==========================================

# Criação da janela principal
janela = tk.Tk()
janela.title("Calculadora")
janela.geometry("360x430")
janela.resizable(0, 0)  # Impede que a janela seja redimensionada
janela.configure(bg="#2c3e50")  # Cor de fundo escura

# Configurações de estilo (Fontes e Cores)
fonte_visor = ('Helvetica', 20, 'bold')
fonte_botoes = ('Helvetica', 14, 'bold')

cor_fundo_visor = "#ecf0f1"
cor_texto = "#ffffff"
cor_numero = "#34495e"  # Azul escuro/cinza para números
cor_operador = "#e67e22"  # Laranja para operações matemáticas
cor_limpar = "#e74c3c"  # Vermelho para o botão 'C'
cor_igual = "#27ae60"  # Verde para o botão '='

# Visor (Entry)
# justify="right" faz com que os números apareçam da direita para a esquerda
visor = tk.Entry(janela, font=fonte_visor, bg=cor_fundo_visor, fg="#2c3e50", borderwidth=0, justify="right")
visor.grid(row=0, column=0, columnspan=4, ipadx=8, ipady=20, pady=15, padx=10)

# ==========================================
# Criação e Posicionamento dos Botões (Grid)
# ==========================================

# Parâmetros padrão para facilitar a criação dos botões
pad = {'padx': 2, 'pady': 2}
dim = {'height': 2, 'width': 5}

# Linha 1: 7, 8, 9, /
tk.Button(janela, text="7", font=fonte_botoes, bg=cor_numero, fg=cor_texto, command=lambda: click_botao("7"),
          **dim).grid(row=1, column=0, **pad)
tk.Button(janela, text="8", font=fonte_botoes, bg=cor_numero, fg=cor_texto, command=lambda: click_botao("8"),
          **dim).grid(row=1, column=1, **pad)
tk.Button(janela, text="9", font=fonte_botoes, bg=cor_numero, fg=cor_texto, command=lambda: click_botao("9"),
          **dim).grid(row=1, column=2, **pad)
tk.Button(janela, text="/", font=fonte_botoes, bg=cor_operador, fg=cor_texto, command=lambda: click_botao("/"),
          **dim).grid(row=1, column=3, **pad)

# Linha 2: 4, 5, 6, *
tk.Button(janela, text="4", font=fonte_botoes, bg=cor_numero, fg=cor_texto, command=lambda: click_botao("4"),
          **dim).grid(row=2, column=0, **pad)
tk.Button(janela, text="5", font=fonte_botoes, bg=cor_numero, fg=cor_texto, command=lambda: click_botao("5"),
          **dim).grid(row=2, column=1, **pad)
tk.Button(janela, text="6", font=fonte_botoes, bg=cor_numero, fg=cor_texto, command=lambda: click_botao("6"),
          **dim).grid(row=2, column=2, **pad)
tk.Button(janela, text="*", font=fonte_botoes, bg=cor_operador, fg=cor_texto, command=lambda: click_botao("*"),
          **dim).grid(row=2, column=3, **pad)

# Linha 3: 1, 2, 3, -
tk.Button(janela, text="1", font=fonte_botoes, bg=cor_numero, fg=cor_texto, command=lambda: click_botao("1"),
          **dim).grid(row=3, column=0, **pad)
tk.Button(janela, text="2", font=fonte_botoes, bg=cor_numero, fg=cor_texto, command=lambda: click_botao("2"),
          **dim).grid(row=3, column=1, **pad)
tk.Button(janela, text="3", font=fonte_botoes, bg=cor_numero, fg=cor_texto, command=lambda: click_botao("3"),
          **dim).grid(row=3, column=2, **pad)
tk.Button(janela, text="-", font=fonte_botoes, bg=cor_operador, fg=cor_texto, command=lambda: click_botao("-"),
          **dim).grid(row=3, column=3, **pad)

# Linha 4: ., 0, C, +
tk.Button(janela, text=".", font=fonte_botoes, bg=cor_numero, fg=cor_texto, command=lambda: click_botao("."),
          **dim).grid(row=4, column=0, **pad)
tk.Button(janela, text="0", font=fonte_botoes, bg=cor_numero, fg=cor_texto, command=lambda: click_botao("0"),
          **dim).grid(row=4, column=1, **pad)
tk.Button(janela, text="C", font=fonte_botoes, bg=cor_limpar, fg=cor_texto, command=limpar_visor, **dim).grid(row=4,
                                                                                                              column=2,
                                                                                                              **pad)
tk.Button(janela, text="+", font=fonte_botoes, bg=cor_operador, fg=cor_texto, command=lambda: click_botao("+"),
          **dim).grid(row=4, column=3, **pad)

# Linha 5: = (Botão largo)
tk.Button(janela, text="=", font=fonte_botoes, bg=cor_igual, fg=cor_texto, command=calcular_resultado, height=2,
          width=25).grid(row=5, column=0, columnspan=4, pady=8)

# Suporte extra: Calcular ao apertar a tecla "Enter" no teclado
janela.bind('<Return>', calcular_resultado)

# Loop principal para manter a janela aberta
janela.mainloop()