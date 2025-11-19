from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.core.window import Window
from kivy.uix.widget import Widget
from kivy.properties import BooleanProperty
from kivy.clock import Clock
from kivy.uix.image import Image, AsyncImage

# Comportamiento para detectar hover (pasar el mouse por encima)
class HoverBehavior(Widget):
    hovered = BooleanProperty(False)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.register_event_type('on_enter')
        self.register_event_type('on_leave')
        Clock.schedule_once(self._bind_mouse)

    def _bind_mouse(self, dt):
        Window.bind(mouse_pos=self._on_mouse_pos)

    def _on_mouse_pos(self, window, pos):
        if not self.get_root_window():
            return
        inside = self.collide_point(*self.to_widget(*pos))
        if inside and not self.hovered:
            self.hovered = True
            self.dispatch('on_enter')
        elif not inside and self.hovered:
            self.hovered = False
            self.dispatch('on_leave')

    def on_enter(self):
        pass

    def on_leave(self):
        pass

# Botón que cambia el puntero al hacer hover
class HoverButton(Button, HoverBehavior):
    def on_enter(self):
        Window.set_system_cursor('hand')  # Cambia el puntero al pasar encima

    def on_leave(self):
        Window.set_system_cursor('arrow')  # Vuelve al normal

class InterfazUsuario(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation='vertical', spacing=10, padding=20, **kwargs)
        self.crear_gui()

    def crear_gui(self):
        # Imagen más grande (usa stretching para ocupar espacio)
        self.imagen = AsyncImage(
            source='https://imgs.search.brave.com/0eZkoGV2S38cChWdUfPo5RcKbGoWhkQUA1zElyn8AfE/rs:fit:860:0:0:0/g:ce/aHR0cHM6Ly9pLnBp/bmltZy5jb20vb3Jp/Z2luYWxzLzkyLzIz/LzQ1LzkyMjM0NTI0/YzczNzhhZmI3YzA2/NGUwZDVlNDY2MjRm/LmpwZw',
            size_hint=(1, 4),
        )
        self.add_widget(self.imagen)

        self.label = Label(text="Ingresa tu nombre:", font_size=18)
        self.add_widget(self.label)

        self.input_nombre = TextInput(hint_text="Nombre", multiline=False, font_size=16)
        self.add_widget(self.input_nombre)

        # Botón que cambia el puntero al hacer hover
        self.boton_saludo = HoverButton(text="Saludar", font_size=20, size_hint=(1, 1))
        self.boton_saludo.bind(on_press=self.saludar_usuario)
        self.add_widget(self.boton_saludo)

        self.resultado = Label(text="", font_size=18)
        self.add_widget(self.resultado)

    def saludar_usuario(self, instance):
        nombre = self.input_nombre.text.strip()
        if nombre:
            self.resultado.text = f"¡Hola, {nombre}!"
        else:
            self.resultado.text = "Por favor, escribe tu nombre."

class Pro(App):
    def build(self):
        return InterfazUsuario()

if __name__ == '__main__':
    Pro().run()