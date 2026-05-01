import tkinter as tk
from tkinter import ttk, messagebox


# ==========================================
# Funções de Lógica e Formatação
# ==========================================

def formatar_telefone(event):
    """
    Monitora o que é digitado e aplica a máscara (XX) XXXXX-XXXX.
    Também impede a digitação de letras no campo de telefone.
    """
    # Pega o que está no campo
    texto = entry_tel.get()

    # Remove tudo que não for número
    apenas_numeros = "".join(filter(str.isdigit, texto))

    # Limita ao máximo de 11 dígitos (DDD + 9 dígitos)
    apenas_numeros = apenas_numeros[:11]

    formatted = ""
    if len(apenas_numeros) > 0:
        # Coloca o primeiro parêntese e os dois primeiros dígitos
        formatted = "(" + apenas_numeros[:2]
    if len(apenas_numeros) > 2:
        # Fecha o parêntese e adiciona o espaço
        formatted += ") " + apenas_numeros[2:7]
    if len(apenas_numeros) > 7:
        # Adiciona o hífen para os últimos 4 dígitos
        formatted += "-" + apenas_numeros[7:]

    # Apaga o campo e insere o texto formatado
    entry_tel.delete(0, tk.END)
    entry_tel.insert(0, formatted)


def adicionar_lead():
    """Valida os dados e insere o novo lead na tabela."""
    nome = entry_nome.get()
    email = entry_email.get()
    tel = entry_tel.get()
    status = combo_status.get()

    # Validação: o telefone formatado deve ter pelo menos 14 ou 15 caracteres
    if nome == "" or email == "" or len(tel) < 14:
        messagebox.showwarning("Aviso", "Por favor, preencha Nome, E-mail e um Telefone válido!")
        return

    # Insere na Treeview
    tabela.insert('', tk.END, values=(nome, email, tel, status))

    # Limpa os campos para o próximo cadastro
    entry_nome.delete(0, tk.END)
    entry_email.delete(0, tk.END)
    entry_tel.delete(0, tk.END)
    messagebox.showinfo("Sucesso", "Lead cadastrado com sucesso!")


def atualizar_status():
    """Atualiza apenas o status do lead selecionado na tabela."""
    item_selecionado = tabela.selection()
    if not item_selecionado:
        messagebox.showwarning("Aviso", "Selecione um lead na tabela para alterar o status!")
        return

    novo_status = combo_status.get()
    valores_antigos = tabela.item(item_selecionado)['values']

    # Atualiza a linha mantendo Nome, Email e Tel, mas mudando o Status
    tabela.item(item_selecionado, values=(valores_antigos[0], valores_antigos[1], valores_antigos[2], novo_status))
    messagebox.showinfo("Atualizado", "Status atualizado com sucesso!")


def excluir_lead():
    """Remove o lead selecionado da lista."""
    item = tabela.selection()
    if item:
        if messagebox.askyesno("Confirmar", "Tem certeza que deseja excluir este lead?"):
            tabela.delete(item)
    else:
        messagebox.showwarning("Aviso", "Selecione um lead para excluir!")


# ==========================================
# Interface Gráfica (GUI)
# ==========================================

janela = tk.Tk()
janela.title("Sistema de Gestão de Leads - CRM")
janela.configure(padx=20, pady=20, bg="#f8f9fa")

# --- Seção de Cadastro ---
frame_input = tk.LabelFrame(janela, text=" Informações do Lead ", padx=15, pady=15, bg="white",
                            font=("Arial", 10, "bold"))
frame_input.grid(row=0, column=0, columnspan=2, sticky="ew", pady=10)

# Nome
tk.Label(frame_input, text="Nome Completo:", bg="white").grid(row=0, column=0, sticky="w")
entry_nome = tk.Entry(frame_input, width=35)
entry_nome.grid(row=0, column=1, padx=5, pady=5)

# Telefone (Com a mágica da formatação)
tk.Label(frame_input, text="Telefone (DDD + Número):", bg="white").grid(row=0, column=2, sticky="w", padx=15)
entry_tel = tk.Entry(frame_input, width=20)
entry_tel.grid(row=0, column=3, padx=5, pady=5)
# O bind faz a função rodar toda vez que você solta uma tecla
entry_tel.bind("<KeyRelease>", formatar_telefone)

# E-mail
tk.Label(frame_input, text="E-mail de Contato:", bg="white").grid(row=1, column=0, sticky="w")
entry_email = tk.Entry(frame_input, width=35)
entry_email.grid(row=1, column=1, padx=5, pady=5)

# Status
tk.Label(frame_input, text="Status do Funil:", bg="white").grid(row=1, column=2, sticky="w", padx=15)
combo_status = ttk.Combobox(frame_input, values=["Novo", "Contato Feito", "Em Negociação", "Fechado", "Perdido"],
                            width=18, state="readonly")
combo_status.grid(row=1, column=3, padx=5, pady=5)
combo_status.current(0)

# Botões de Ação
btn_salvar = tk.Button(frame_input, text="Cadastrar Lead", bg="#27ae60", fg="white", font=("Arial", 9, "bold"),
                       width=15, command=adicionar_lead)
btn_salvar.grid(row=2, column=1, pady=15)

btn_mudar_status = tk.Button(frame_input, text="Atualizar Status", bg="#f39c12", fg="white", font=("Arial", 9, "bold"),
                             width=15, command=atualizar_status)
btn_mudar_status.grid(row=2, column=3, pady=15)

# --- Tabela de Leads ---
style = ttk.Style()
style.configure("Treeview.Heading", font=("Arial", 10, "bold"))

colunas = ('nome', 'email', 'tel', 'status')
tabela = ttk.Treeview(janela, columns=colunas, show='headings', height=12)

tabela.heading('nome', text='Nome do Cliente')
tabela.heading('email', text='E-mail')
tabela.heading('tel', text='Telefone')
tabela.heading('status', text='Status Atual')

tabela.column('nome', width=250)
tabela.column('email', width=200)
tabela.column('tel', width=150, anchor="center")
tabela.column('status', width=130, anchor="center")

tabela.grid(row=1, column=0, columnspan=2, pady=10)

# --- Botão de Excluir (Rodapé) ---
btn_excluir = tk.Button(janela, text="Remover Lead Selecionado", bg="#e74c3c", fg="white", command=excluir_lead)
btn_excluir.grid(row=2, column=0, columnspan=2, sticky="ew", pady=5)

janela.mainloop()