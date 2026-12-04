# Autor: Jonathán Herrera Arellano | Version: 1.2.0
from PyQt5.QtWidgets import (
    QApplication, QWidget, QPushButton, QLabel,
    QListWidget, QLineEdit, QTextEdit, QInputDialog,
    QHBoxLayout, QVBoxLayout, QMessageBox, QShortcut
)
from PyQt5.QtGui import QKeySequence
from notes_manager import NotesManager
import storage
import sys


# ── Interfaz ─────────────────────────────────────────────────────────────────

class AppNotas(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Notas inteligentes (Zoom: Control +, - y 0)")
        self.resize(900, 600)
        self.nivel_zoom = 0

        # El manager guarda y carga las notas desde notas.json
        self.manager = NotesManager("notas.json")

        self.crear_interfaz()
        self.conectar_eventos()
        self.recargar_lista_visual()

    def crear_interfaz(self):
        # Widgets
        self.list_notes      = QListWidget()
        self.list_notes_label = QLabel("Lista de notas")

        self.button_note_create = QPushButton("Crear nota")
        self.button_note_del    = QPushButton("Eliminar nota")
        self.button_note_save   = QPushButton("Guardar nota")

        self.label_title = QLabel("Título de la nota")
        self.field_text = QTextEdit()
        self.field_text.zoomIn(2)

        self.field_tag       = QLineEdit()
        self.field_tag.setPlaceholderText("Ingresar etiqueta...")
        self.button_tag_add    = QPushButton("Añadir etiqueta")
        self.button_tag_del    = QPushButton("Remover etiqueta")
        self.button_tag_search = QPushButton("Buscar notas por etiqueta")
        self.list_tags       = QListWidget()
        self.list_tags_label  = QLabel("Etiquetas de la nota")

        # Layout
        layout_notes = QHBoxLayout()

        col_1 = QVBoxLayout()
        col_1.addWidget(self.label_title)
        col_1.addWidget(self.field_text)

        col_2 = QVBoxLayout()
        col_2.addWidget(self.list_notes_label)
        col_2.addWidget(self.list_notes)

        row_1 = QHBoxLayout()
        row_1.addWidget(self.button_note_create)
        row_1.addWidget(self.button_note_del)
        col_2.addLayout(row_1)

        row_2 = QHBoxLayout()
        row_2.addWidget(self.button_note_save)
        col_2.addLayout(row_2)

        col_2.addWidget(self.list_tags_label)
        col_2.addWidget(self.list_tags)
        col_2.addWidget(self.field_tag)

        row_3 = QHBoxLayout()
        row_3.addWidget(self.button_tag_add)
        row_3.addWidget(self.button_tag_del)
        col_2.addLayout(row_3)

        row_4 = QHBoxLayout()
        row_4.addWidget(self.button_tag_search)
        col_2.addLayout(row_4)

        layout_notes.addLayout(col_1, stretch=2)
        layout_notes.addLayout(col_2, stretch=1)
        self.setLayout(layout_notes)


# ── Eventos ───────────────────────────────────────────────────────────────────

    def conectar_eventos(self):
        self.list_notes.itemClicked.connect(self.show_note)
        self.button_note_create.clicked.connect(self.add_note)
        self.button_note_del.clicked.connect(self.delete_note)
        self.button_note_save.clicked.connect(self.save_note)

        self.button_tag_add.clicked.connect(self.add_tag)
        self.button_tag_del.clicked.connect(self.remove_tag)
        self.button_tag_search.clicked.connect(self.search_by_tag)

        atajo_zoom_in = QShortcut(QKeySequence.ZoomIn, self.field_text)
        atajo_zoom_in.activated.connect(self.zoom_in)

        atajo_zoom_out = QShortcut(QKeySequence.ZoomOut, self.field_text)
        atajo_zoom_out.activated.connect(self.zoom_out)

        atajo_reset_zoom = QShortcut(QKeySequence("Ctrl+0"), self.field_text)
        atajo_reset_zoom.activated.connect(self.reset_zoom)


# ── Helpers ───────────────────────────────────────────────────────────────────

    def get_selected_note(self):
        """Devuelve la nota (diccionario) seleccionada, o None si no hay ninguna."""
        items = self.list_notes.selectedItems()
        if not items:
            return None
        texto = items[0].text()  # Ej: "[7] Mi Nota"
        id_nota = int(texto.split("]")[0].replace("[", ""))
        return self.manager.obtener_nota_por_id(id_nota)


    def recargar_lista_visual(self):
        """Limpia y vuelve a llenar la lista con las notas del manager."""
        self.list_notes.clear()
        for nota in self.manager.notas:
            self.list_notes.addItem(f"[{nota['id']}] {nota['titulo']}")


    def refresh_tags(self, nota):
        """Muestra las etiquetas de la nota indicada."""
        self.list_tags.clear()
        if nota is not None:
            self.list_tags.addItems(nota.get("etiquetas", []))


    def guardar_todo(self):
        """Guarda todas las notas (con sus etiquetas) en notas.json."""
        storage.guardar_notas(self.manager.notas, self.manager.ruta_archivo)


# ── Funcionalidad de notas ────────────────────────────────────────────────────

    def show_note(self):
        nota = self.get_selected_note()
        if nota is None:
            return
        self.label_title.setText(nota["titulo"])
        self.field_text.setPlainText(nota["contenido"])
        self.refresh_tags(nota)


    def add_note(self):
        note_name, ok = QInputDialog.getText(self, "Añadir nota", "Nombre de nota:")
        if ok and note_name.strip():
            nota = self.manager.agregar_nota(note_name, "")
            if nota is None:
                QMessageBox.warning(self, "Aviso", "No se pudo crear la nota.")
                return
            nota["etiquetas"] = []   # las etiquetas se guardan dentro de la nota
            self.guardar_todo()

            self.recargar_lista_visual()
            # Selecciona la nota recién creada (la última de la lista)
            self.list_notes.setCurrentRow(len(self.manager.notas) - 1)
            self.label_title.setText(nota["titulo"])
            self.field_text.clear()
            self.refresh_tags(nota)


    def delete_note(self):
        nota = self.get_selected_note()
        if nota is None:
            QMessageBox.warning(self, "Aviso", "Selecciona una nota para eliminar.")
            return
        confirm = QMessageBox.question(
            self, "Confirmar",
            f"¿Eliminar la nota «{nota['titulo']}»?",
            QMessageBox.Yes | QMessageBox.No
        )
        if confirm == QMessageBox.Yes:
            self.manager.eliminar_nota(nota["id"])
            self.recargar_lista_visual()
            self.label_title.setText("Título de la nota")
            self.field_text.clear()
            self.list_tags.clear()


    def save_note(self):
        nota = self.get_selected_note()
        if nota is None:
            QMessageBox.warning(self, "Aviso", "Selecciona una nota para guardar.")
            return
        contenido = self.field_text.toPlainText()
        self.manager.actualizar_nota(nota["id"], nota["titulo"], contenido)


# ── Funcionalidad de etiquetas ────────────────────────────────────────────────

    def add_tag(self):
        nota = self.get_selected_note()
        if nota is None:
            QMessageBox.warning(self, "Aviso", "Selecciona una nota primero.")
            return
        tag = self.field_tag.text().strip()
        if not tag:
            return

        # Si es una nota que aún no tenía etiquetas, se las creamos
        if "etiquetas" not in nota:
            nota["etiquetas"] = []

        if tag in nota["etiquetas"]:
            QMessageBox.information(self, "Info", "Esa etiqueta ya existe en la nota.")
            return
        nota["etiquetas"].append(tag)
        self.guardar_todo()
        self.refresh_tags(nota)
        self.field_tag.clear()


    def remove_tag(self):
        nota = self.get_selected_note()
        if nota is None:
            QMessageBox.warning(self, "Aviso", "Selecciona una nota primero.")
            return
        selected_tags = self.list_tags.selectedItems()
        if not selected_tags:
            QMessageBox.warning(self, "Aviso", "Selecciona una etiqueta para remover.")
            return
        tag = selected_tags[0].text()
        nota["etiquetas"].remove(tag)
        self.guardar_todo()
        self.refresh_tags(nota)


    def search_by_tag(self):
        tag, ok = QInputDialog.getText(self, "Buscar por etiqueta", "Etiqueta:")
        if not ok or not tag.strip():
            return
        tag = tag.strip()
        results = [n["titulo"] for n in self.manager.notas if tag in n.get("etiquetas", [])]
        if results:
            QMessageBox.information(
                self, "Resultados",
                f"Notas con la etiqueta «{tag}»:\n\n" + "\n".join(f"• {r}" for r in results)
            )
        else:
            QMessageBox.information(self, "Resultados", f"No hay notas con la etiqueta «{tag}».")


# ── Zoom ──────────────────────────────────────────────────────────────────────

    def zoom_in(self):
        if self.nivel_zoom <= 24:
            self.field_text.zoomIn(2)
            self.nivel_zoom += 2

    def zoom_out(self):
        if self.nivel_zoom >= -2:
            self.field_text.zoomOut(2)
            self.nivel_zoom -= 2

    def reset_zoom(self):
        if self.nivel_zoom > 0:
            self.field_text.zoomOut(self.nivel_zoom)
        elif self.nivel_zoom < 0:
            self.field_text.zoomIn(abs(self.nivel_zoom))
        self.nivel_zoom = 0


# ── Inicio ────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = AppNotas()
    ventana.show()
    sys.exit(app.exec_())