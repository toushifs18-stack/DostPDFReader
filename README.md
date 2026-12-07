# DostPDFReader
My Android PDF Reader 
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button


class DostPDFReader(App):

    def build(self):
        layout = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=15
        )

        title = Label(
            text="Dost PDF Reader",
            font_size=28
        )

        open_button = Button(
            text="Open PDF",
            font_size=20
        )

        layout.add_widget(title)
        layout.add_widget(open_button)

        return layout


if __name__ == "__main__":
    DostPDFReader().run()
