import tkinter as tk
from tkinter import ttk, messagebox


# --- Lógica do Sistema ---

def calcular_total_item(qtd, preco):
    return qtd * preco


def adicionar_novo_produto():
    nome = entry_nome.get()
    qtd = entry_qtd.get()
    preco = entry_preco.get()

    if nome == "" or qtd == "" or preco == "":
        messagebox.showwarning("Aviso", "Preencha todos os campos de cadastro!")
        return

    try:
        q = int(qtd)
        p = float(preco.replace(',', '.'))  # Aceita vírgula ou ponto
        total = calcular_total_item(q, p)

        # Insere na tabela: Nome, Qtd, Preço Un., Total
        tabela.insert('', tk.END, values=(nome, q, f"R$ {p:.2f}", f"R$ {total:.2f}"))

        # Limpa campos
        entry_nome.delete(0, tk.END)
        entry_qtd.delete(0, tk.END)
        entry_preco.delete(0, tk.END)
    except ValueError:
        messagebox.showerror("Erro", "Quantidade deve ser número inteiro e Preço deve ser numérico!")


def alterar_quantidade(operacao):
    item_selecionado = tabela.selection()

    if not item_selecionado:
        messagebox.showwarning("Aviso", "Selecione um produto na tabela!")
        return

    try:
        valor_mov = int(entry_movimentacao.get())
    except ValueError:
        messagebox.showerror("Erro", "Digite uma quantidade válida para movimentar!")
        return

    # Pega os dados atuais da linha
    valores = tabela.item(item_selecionado)['values']
    nome_prod = valores[0]
    qtd_atual = int(valores[1])
    # Remove o 'R$ ' para conseguir converter o preço de volta para número
    preco_un = float(valores[2].replace("R$ ", "").replace(",", "."))

    if operacao == "saida":
        if valor_mov > qtd_atual:
            messagebox.showerror("Erro", "Estoque insuficiente!")
            return
        nova_qtd = qtd_atual - valor_mov
    else:
        nova_qtd = qtd_atual + valor_mov

    novo_total = calcular_total_item(nova_qtd, preco_un)

    # Atualiza a linha com os novos cálculos
    tabela.item(item_selecionado, values=(nome_prod, nova_qtd, f"R$ {preco_un:.2f}", f"R$ {novo_total:.2f}"))
    entry_movimentacao.delete(0, tk.END)


def excluir_produto():
    item = tabela.selection()
    if item and messagebox.askyesno("Confirmar", "Excluir este produto?"):
        tabela.delete(item)


# --- Interface ---

janela = tk.Tk()
janela.title("Controle de Estoque com Avaliação de Valor")
janela.configure(padx=20, pady=20)

# 1. Cadastro
frame_cad = tk.LabelFrame(janela, text=" 1. Novo Produto ", padx=10, pady=10)
frame_cad.grid(row=0, column=0, columnspan=2, sticky="ew", pady=5)

tk.Label(frame_cad, text="Produto:").grid(row=0, column=0)
entry_nome = tk.Entry(frame_cad, width=20)
entry_nome.grid(row=0, column=1, padx=5)

tk.Label(frame_cad, text="Qtd:").grid(row=0, column=2)
entry_qtd = tk.Entry(frame_cad, width=8)
entry_qtd.grid(row=0, column=3, padx=5)

tk.Label(frame_cad, text="Preço Un:").grid(row=0, column=4)
entry_preco = tk.Entry(frame_cad, width=10)
entry_preco.grid(row=0, column=5, padx=5)

btn_add = tk.Button(frame_cad, text="Cadastrar", bg="#3498db", fg="white", command=adicionar_novo_produto)
btn_add.grid(row=0, column=6, padx=10)

# 2. Tabela
colunas = ('prod', 'qtd', 'preco', 'total')
tabela = ttk.Treeview(janela, columns=colunas, show='headings', height=10)
tabela.heading('prod', text='Produto')
tabela.heading('qtd', text='Qtd em Estoque')
tabela.heading('preco', text='Preço Unitário')
tabela.heading('total', text='Valor em Estoque (Total)')

tabela.column('prod', width=200)
tabela.column('qtd', width=100, anchor="center")
tabela.column('preco', width=120, anchor="center")
tabela.column('total', width=150, anchor="center")
tabela.grid(row=1, column=0, columnspan=2, pady=10)

# 3. Movimentação
frame_mov = tk.LabelFrame(janela, text=" 2. Movimentação de Saída/Entrada ", padx=10, pady=10)
frame_mov.grid(row=2, column=0, sticky="ew", pady=5)

tk.Label(frame_mov, text="Qtd para movimentar:").grid(row=0, column=0)
entry_movimentacao = tk.Entry(frame_mov, width=10)
entry_movimentacao.grid(row=0, column=1, padx=5)

tk.Button(frame_mov, text="(+) Entrada", bg="#27ae60", fg="white", width=10,
          command=lambda: alterar_quantidade("entrada")).grid(row=0, column=2, padx=2)
tk.Button(frame_mov, text="(-) Saída", bg="#e67e22", fg="white", width=10,
          command=lambda: alterar_quantidade("saida")).grid(row=0, column=3, padx=2)

# 4. Excluir
tk.Button(janela, text="Remover Produto", bg="#c0392b", fg="white", command=excluir_produto).grid(row=3, column=0,
                                                                                                  columnspan=2,
                                                                                                  sticky="ew", pady=10)

janela.mainloop()