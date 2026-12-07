
import os
from io import BytesIO

import fitz
from kivy.app import App
from kivy.utils import platform
from kivy.core.image import Image as CoreImage
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.image import Image
from kivy.uix.scrollview import ScrollView
from kivy.uix.filechooser import FileChooserListView
from kivy.uix.popup import Popup


class DostPDFReader(App):

    def build(self):
        self.pdf = None
        self.page_number = 0
        self.zoom = 1.0

        layout = BoxLayout(
            orientation="vertical",
            padding=10,
            spacing=8
        )

        title = Label(
            text="Dost PDF Reader",
            font_size=26,
            size_hint_y=None,
            height=55
        )

        open_btn = Button(
            text="Open PDF",
            size_hint_y=None,
            height=55
        )
        open_btn.bind(on_press=self.open_file)

        controls = BoxLayout(
            size_hint_y=None,
            height=50,
            spacing=5
        )

        prev_btn = Button(text="Previous")
        prev_btn.bind(on_press=self.previous_page)

        next_btn = Button(text="Next")
        next_btn.bind(on_press=self.next_page)

        zoom_out = Button(text="Zoom -")
        zoom_out.bind(on_press=self.zoom_minus)

        zoom_in = Button(text="Zoom +")
        zoom_in.bind(on_press=self.zoom_plus)

        for btn in [prev_btn, next_btn, zoom_out, zoom_in]:
            controls.add_widget(btn)

        self.page_label = Label(
            text="No PDF opened",
            size_hint_y=None,
            height=35
        )

        self.status = Label(
            text="Welcome!",
            size_hint_y=None,
            height=30
        )

        self.pdf_image = Image(
            size_hint=(None, None),
            allow_stretch=True,
            keep_ratio=True
        )

        self.scroll = ScrollView()
        self.scroll.add_widget(self.pdf_image)

        layout.add_widget(title)
        layout.add_widget(open_btn)
        layout.add_widget(controls)
        layout.add_widget(self.page_label)
        layout.add_widget(self.status)
        layout.add_widget(self.scroll)

        return layout

    def open_file(self, instance):
        start_path = (
            "/storage/emulated/0/Download"
            if platform == "android"
            else os.path.expanduser("~")
        )

        if not os.path.isdir(start_path):
            start_path = os.path.expanduser("~")

        chooser = FileChooserListView(
            path=start_path,
            filters=["*.pdf"]
        )

        content = BoxLayout(orientation="vertical")
        content.add_widget(chooser)

        select_btn = Button(
            text="Open Selected PDF",
            size_hint_y=None,
            height=50
        )

        content.add_widget(select_btn)

        popup = Popup(
            title="Choose a PDF",
            content=content,
            size_hint=(0.95, 0.95)
        )

        def select_pdf(instance):
            if chooser.selection:
                path = chooser.selection[0]

                try:
                    if self.pdf:
                        self.pdf.close()

                    self.pdf = fitz.open(path)
                    self.page_number = 0
                    self.zoom = 1.0
                    self.show_page()
                    popup.dismiss()

                except Exception as error:
                    self.status.text = "Cannot open PDF: " + str(error)

        select_btn.bind(on_press=select_pdf)
        popup.open()

    def show_page(self):
        if not self.pdf:
            return

        page = self.pdf.load_page(self.page_number)

        matrix = fitz.Matrix(self.zoom, self.zoom)
        pix = page.get_pixmap(matrix=matrix, alpha=False)

        image_data = BytesIO(pix.tobytes("png"))
        texture = CoreImage(
            image_data,
            ext="png"
        ).texture

        self.pdf_image.texture = texture
        self.pdf_image.size = texture.size

        self.page_label.text = (
            f"Page {self.page_number + 1} / {len(self.pdf)}"
        )

        self.status.text = "PDF opened successfully!"

    def next_page(self, instance):
        if self.pdf and self.page_number < len(self.pdf) - 1:
            self.page_number += 1
            self.show_page()

    def previous_page(self, instance):
        if self.pdf and self.page_number > 0:
            self.page_number -= 1
            self.show_page()

    def zoom_plus(self, instance):
        if self.pdf and self.zoom < 3:
            self.zoom += 0.25
            self.show_page()

    def zoom_minus(self, instance):
        if self.pdf and self.zoom > 0.5:
            self.zoom -= 0.25
            self.show_page()


if __name__ == "__main__":
    DostPDFReader().run()
    
