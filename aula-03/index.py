import customtkinter as ctk # type: ignore
from tkinter import messagebox

def verificar_nota():
    nota_texto = entry.get()
    # aceita decimal e verifica se é número
    if nota_texto.replace(".", "", 1).isdigit():
        nota = float(nota_texto)

        # 🌟 Novas condições de resultado
        if nota == 10:
            resultado = "Parabéns, nota máxima!"
        elif 9 <= nota <= 9.9:
            resultado = "Quase perfeito!"
        elif nota >= 7:
            resultado = "Aprovado!"
        elif nota >= 5:
            resultado = "Recuperação!"
        elif 0 <= nota <= 4.9:
            resultado = "Reprovado com baixa nota."
        else:
            resultado = "Nota inválida."

        messagebox.showinfo("Resultado", f"Situação: {resultado}")
    else:
        messagebox.showerror("Erro", "Digite um número válido.")

# ===== Configuração da Janela CustomTkinter =====
ctk.set_appearance_mode("dark")            # "light", "dark" ou "system"
ctk.set_default_color_theme("blue")        # "blue", "green", "dark-blue"

root = ctk.CTk()
root.title("Verificador de Nota")
root.geometry("350x220")

# ===== Widgets =====
ctk.CTkLabel(root,
             text="Digite a nota do aluno:",
             font=("Segoe UI", 14)).pack(pady=10)

entry = ctk.CTkEntry(root, font=("Segoe UI", 14), width=200)
entry.pack(pady=8)

ctk.CTkButton(root,
              text="Verificar",
              command=verificar_nota).pack(pady=15)

root.mainloop()
