import customtkinter as ctk

ctk.set_appearance_mode("dark")  # dark, light ou system
ctk.set_default_color_theme("blue")

janela = ctk.CTk()
janela.title("Meu Aplicativo")
janela.geometry("400x300")

label = ctk.CTkLabel(janela, text="Olá, Miguel!")
label.pack(pady=20)

botao = ctk.CTkButton(janela, text="Clique aqui")
botao.pack(pady=10)

janela.mainloop()