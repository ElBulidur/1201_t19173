
class Copo:
    def __init__(self):
        self.material = ""
        self.cor = "Transparente"
        self.tamanho = "250ml"
        self.status = "Sem detalhe"
        
    def quebrar(self):
        self.status = "Quebrado"
        
copo_americano = Copo()

print(copo_americano)

print(copo_americano.status)

copo_americano.quebrar()

print(copo_americano.status)


nome = "julio"

print(nome.upper())



class GetOrigem:
    def __init__(self, tipo="db", url=""):
        pass
    
    

from tkinter import *
from tkinter import ttk
root = Tk()
frm = ttk.Frame(root, padding=10)
frm.grid()
ttk.Label(frm, text="Hello World!").grid(column=0, row=0)
ttk.Button(frm, text="Quit", command=root.destroy).grid(column=1, row=0)
root.mainloop()