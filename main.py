from kivymd.app import MDApp
from kivymd.uix.label import MDLabel

class MiApp(MDApp):
    def build(self):
        return MDLabel(
            text="Hola mundo desde KivyMD",
            halign="center"
        )

MiApp().run()