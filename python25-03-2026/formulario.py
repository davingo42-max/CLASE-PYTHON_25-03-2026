import tkinter as Ventana #colocar sobre-nombre

class Formulario:
    def __init__(self):
        self.color = "rojo"
        self.entry_nombre = " "
        self.entry_cedula = " "
        self.entry_pais = " "
        self.entry_sangre = " "
        self.entry_telefono = " "

        self.label_resultado = " "
        self.formulario = " "
        self.almacenamiento = []

    def iniciar_ventana(self):
        self.formulario = Ventana.Tk() #widgets
        self.formulario.title("Registro de usuario")
        self.formulario.geometry("800x800")
        self.formulario.resizable(False, False)
        self.formulario.config(bg="white", cursor="hand2") #solo usar cuando el objeto o widgets este creado
        return self.formulario #hago retorno porque my loop finaliza al final del codigo
    
    def iniciar_preguntas(self):
        #label --> titulos textos
        label_nombre = Ventana.Label(text = "digite el nombre del cliente: ")
        label_nombre.config(padx=10, pady = 10, borderwidth=2, fg = "black")
        label_nombre.pack()
        #entry ----> input text ---->cajitas de texto
        self.entry_nombre = Ventana.Entry(self.formulario)
        self.entry_nombre.config(bg = "grey")
        self.entry_nombre.pack()

        label_cedula = Ventana.Label(text = "Digite su Cedula ")
        label_cedula.config(padx=10, pady = 10, borderwidth=2, fg = "black")
        label_cedula.pack()
        self.entry_cedula = Ventana.Entry(self.formulario)
        self.entry_cedula.config(bg = "blue")
        self.entry_cedula.pack()

        label_pais = Ventana.Label(text = "Digite su Pais de Origen ")
        label_pais.config(padx=10, pady = 10, borderwidth=2, fg = "black")
        label_pais.pack()
        self.entry_pais = Ventana.Entry(self.formulario)
        self.entry_pais.config(bg = "pink")
        self.entry_pais.pack()

        label_sangre = Ventana.Label(text = "Digite su Tipo de Sangre ")
        label_sangre.config(padx=10, pady = 10, borderwidth=2, fg = "black")
        label_sangre.pack()
        self.entry_sangre = Ventana.Entry(self.formulario)
        self.entry_sangre.config(bg = "red")
        self.entry_sangre.pack()

        label_telefono = Ventana.Label(text = "Digite su Telefono ")
        label_telefono.config(padx=10, pady = 10, borderwidth=2, fg = "black")
        label_telefono.pack()
        self.entry_telefono = Ventana.Entry(self.formulario)
        self.entry_telefono.config(bg = "green")
        self.entry_telefono.pack()

        #button ----> boton
        boton_enviar = Ventana.Button(self.formulario, text="Enviar", command=self.hacer_clic) #para enviar informacion, usar Lambda
        boton_enviar.configure(bg="blue")
        boton_enviar.pack()  

    def hacer_clic(self):
        n = self.entry_nombre.get()
        c = self.entry_cedula.get()
        p = self.entry_pais.get()
        s = self.entry_sangre.get()
        t = self.entry_telefono.get()

        if n == "" or c == "" or p == "" or s == "" or t == "":
            print("Campos vacios")
        else:
            print("Campos validos")
            self.almacenamiento = [n, c, p, s, t]
            print(self.almacenamiento)
            
        print("Clic....")
