import tkinter as tk
import subprocess

def analizar():
    
    codigo = caja_entrada.get("1.0", tk.END)
    
    
    with open("codigo.txt", "w") as archivo:
        archivo.write(codigo)
        
    
    resultado = subprocess.run(["./lexer.exe"], stdin=open("codigo.txt", "r"), capture_output=True, text=True)
    
    
    caja_salida.delete("1.0", tk.END)
    caja_salida.insert(tk.END, resultado.stdout)


ventana = tk.Tk()
ventana.title("Analizador Léxico - MiniLang")
ventana.geometry("450x550")


tk.Label(ventana, text="Escribe tu código aquí:").pack(pady=5)
caja_entrada = tk.Text(ventana, height=12, width=50)
caja_entrada.pack()


tk.Button(ventana, text="Analizar Código", bg="lightblue", command=analizar).pack(pady=10)


tk.Label(ventana, text="Resultado del Análisis:").pack(pady=5)
caja_salida = tk.Text(ventana, height=12, width=50)
caja_salida.pack()

ventana.mainloop()