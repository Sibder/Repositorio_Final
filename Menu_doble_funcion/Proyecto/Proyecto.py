# Integrantes: Edwin Ocampo - Sebastian Isaza - Andrés Martinez
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
import math

class MainApp(App):
    def build(self):
        self.layout=BoxLayout(orientation='vertical', padding=20, spacing=10)
        self.mostrar_inicio()
        return self.layout

    def mostrar_inicio(self):
        self.layout.clear_widgets()

        self.label=Label(text="Seleccione un menu para ejecutar:", font_size=20)
        self.layout.add_widget(self.label)

        self.btn_menu1=Button(
            text="Ejecutar Menu 1 (Numeros y operaciones)",
            font_size=18,
            background_color=(0.2, 0.6, 1, 1)
        )
        self.btn_menu1.bind(on_press=self.mostrar_menu1)
        self.layout.add_widget(self.btn_menu1)

        self.btn_menu2=Button(
            text="Ejecutar Menu 2 (Funciones varias)",
            font_size=18,
            background_color=(0.4, 1, 0.4, 1)
        )
        self.btn_menu2.bind(on_press=self.mostrar_menu2)
        self.layout.add_widget(self.btn_menu2)

    def mostrar_menu1(self, instance):
        self.layout.clear_widgets()

        self.label=Label(text="Menu 1: Ingrese numeros", font_size=20)
        self.layout.add_widget(self.label)

        self.input_numeros=TextInput(hint_text="Escribe los numeros separados por coma", multiline=False)
        self.layout.add_widget(self.input_numeros)

        self.btn_calcular=Button(text="Calcular", font_size=18, background_color=(0.6, 0.8, 1, 1))
        self.btn_calcular.bind(on_press=self.ejecutar_menu1)
        self.layout.add_widget(self.btn_calcular)

        self.btn_volver=Button(text="Volver al inicio", font_size=18, background_color=(1, 0.6, 0.6, 1))
        self.btn_volver.bind(on_press=self.volver_inicio)
        self.layout.add_widget(self.btn_volver)

    def ejecutar_menu1(self, instance):
        try:
            numeros=[float(n.strip()) for n in self.input_numeros.text.split(",") if n.strip()]
            if len(numeros) < 2:
                self.btn_calcular.text="Debes ingresar al menos 2 numeros"
                return

            multiplos=[n for n in numeros if n % 3 == 0]
            seno_segundo = math.sin(math.radians(numeros[1]))
            tang_primero = math.tan(math.radians(numeros[0]))
            residuo=numeros[0] % numeros[1]

            resultado=(
                f"Numeros: {numeros}\n"
                f"Multiplos de 3: {multiplos}\n"
                f"Seno del segundo: {seno_segundo:.4f}\n"
                f"Tangente del primero: {tang_primero:.4f}\n"
                f"Residuo: {residuo:.2f}"
            )

            self.btn_calcular.text=resultado

        except ValueError:
            self.btn_calcular.text="Error: ingrese solo numeros validos."

    def mostrar_menu2(self, instance):
        self.layout.clear_widgets()

        self.label=Label(text="Menu 2: Seleccione una funcion", font_size=20)
        self.layout.add_widget(self.label)

        self.btn1=Button(text="Contar caracteres", font_size=18)
        self.btn1.bind(on_press=self.contar_caracteres)
        self.layout.add_widget(self.btn1)

        self.btn2=Button(text="Calcular factorial", font_size=18)
        self.btn2.bind(on_press=self.factorial)
        self.layout.add_widget(self.btn2)

        self.btn3=Button(text="Suma sucesiva", font_size=18)
        self.btn3.bind(on_press=self.sucesivo)
        self.layout.add_widget(self.btn3)

        self.btn_volver=Button(text="Volver al inicio", font_size=18, background_color=(1, 0.6, 0.6, 1))
        self.btn_volver.bind(on_press=self.volver_inicio)
        self.layout.add_widget(self.btn_volver)

    def contar_caracteres(self, instance):
        self.layout.clear_widgets()
        self.label=Label(text="Escribe un mensaje:", font_size=20)
        self.layout.add_widget(self.label)

        self.input_msg=TextInput(hint_text="Mensaje", multiline=False)
        self.layout.add_widget(self.input_msg)

        self.btn_resultado=Button(text="Contar", font_size=18)
        self.btn_resultado.bind(on_press=self.mostrar_caracteres)
        self.layout.add_widget(self.btn_resultado)

        self.btn_volver=Button(text="Volver al menu 2", font_size=18)
        self.btn_volver.bind(on_press=self.mostrar_menu2)
        self.layout.add_widget(self.btn_volver)

    def mostrar_caracteres(self, instance):
        msg=self.input_msg.text
        cantidad=len(msg)
        self.btn_resultado.text=f"El mensaje tiene {cantidad} caracteres"

    def factorial(self, instance):
        self.layout.clear_widgets()
        self.label=Label(text="Ingresa un numero para factorial:", font_size=20)
        self.layout.add_widget(self.label)

        self.input_num=TextInput(hint_text="Numero entero", multiline=False)
        self.layout.add_widget(self.input_num)

        self.btn_resultado=Button(text="Calcular", font_size=18)
        self.btn_resultado.bind(on_press=self.mostrar_factorial)
        self.layout.add_widget(self.btn_resultado)

        self.btn_volver=Button(text="Volver al menu 2", font_size=18)
        self.btn_volver.bind(on_press=self.mostrar_menu2)
        self.layout.add_widget(self.btn_volver)

    def mostrar_factorial(self, instance):
        try:
            n=int(self.input_num.text)
            if n<0:
                self.btn_resultado.text = "El factorial no esta definido para negativos"
            else:
                self.btn_resultado.text = f"El factorial de {n} es {math.factorial(n):,}"
        except ValueError:
            self.btn_resultado.text = "Por favor, ingrese un numero valido"

    def sucesivo(self, instance):
        self.layout.clear_widgets()
        self.label=Label(text="Ingresa un numero entero:", font_size=20)
        self.layout.add_widget(self.label)

        self.input_num=TextInput(hint_text="Numero entero", multiline=False)
        self.layout.add_widget(self.input_num)

        self.btn_resultado=Button(text="Sumar", font_size=18)
        self.btn_resultado.bind(on_press=self.mostrar_sucesivo)
        self.layout.add_widget(self.btn_resultado)

        self.btn_volver=Button(text="Volver al menu 2", font_size=18)
        self.btn_volver.bind(on_press=self.mostrar_menu2)
        self.layout.add_widget(self.btn_volver)

    def mostrar_sucesivo(self, instance):
        try:
            n=int(self.input_num.text)
            if n<1:
                self.btn_resultado.text="Debes ingresar un numero mayor o igual a 1"
            else:
                suma=sum(range(1, n + 1))
                self.btn_resultado.text= f"Suma total: {suma}"
        except ValueError:
            self.btn_resultado.text="Por favor, ingrese un numero valido"

    def volver_inicio(self, instance):
        self.layout.clear_widgets()
        self.mostrar_inicio()


if __name__ == "__main__":
    MainApp().run()