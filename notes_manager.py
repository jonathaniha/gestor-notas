"""
notes_manager.py - Lógica de negocio para la gestión de notas en memoria.
Desacoplada de la interfaz gráfica y conectada a storage.py.
"""
from typing import Optional, List, Dict
import storage


class NotesManager:
    def __init__(self, ruta_archivo: str = "notas.json"):
        self.ruta_archivo = ruta_archivo
        # Cargamos las notas existentes usando nuestro módulo defensivo de ayer
        self.notas: List[Dict] = storage.cargar_notas(self.ruta_archivo)

    def _generar_siguiente_id(self) -> int:
        """Calcula el siguiente ID disponible de forma segura."""
        if not self.notas:
            return 1
        return max(nota["id"] for nota in self.notas) + 1


    # ==========================================
    # RETO 1: CREAR NOTA (CREATE)
    # ==========================================
    def agregar_nota(self, titulo: str, contenido: str, categoria: str = "General", etiquetas: list = []) -> Optional[Dict]:
        """
        Valida que el título no esté vacío (elimina espacios en blanco con .strip()).
        Si el título está vacío, debe retornar None.
        Si es válido:
          1. Genera un nuevo ID con self._generar_siguiente_id().
          2. Crea el diccionario de la nota con: 'id', 'titulo', 'contenido', 'categoria'.
          3. Agrega la nota a self.notas.
          4. Llama a storage.guardar_notas(self.notas, self.ruta_archivo).
          5. Retorna la nota recién creada.
        """
        # TODO: Implementa la validación del título y la creación de la nota
        if titulo.strip():
            nuevo_id = self._generar_siguiente_id()
            nota = {
                "id": nuevo_id,
                "titulo": titulo.strip(),
                "contenido": contenido,
                "categoria": categoria,
                "etiquetas": etiquetas
            }
            self.notas.append(nota)
            if self._guardar():
                return nota
            else:
                return None  
        else:
            return None


    # ==========================================
    # RETO 2: BUSCAR NOTA POR ID (READ)
    # ==========================================
    def obtener_nota_por_id(self, id_nota: int) -> Optional[Dict]:
        """
        Recorre self.notas y retorna el diccionario de la nota cuyo 'id' coincida con id_nota.
        Si no se encuentra ninguna nota con ese ID, retorna None.
        """
        # TODO: Implementa la búsqueda lineal por ID
        for nota in self.notas:
            if nota["id"] == id_nota:
                return nota
        return None


    # ==========================================
    # RETO 3: ACTUALIZAR NOTA (UPDATE)
    # ==========================================
    def actualizar_nota(self, id_nota: int, nuevo_titulo: str, nuevo_contenido: str) -> bool:
        """
        Busca la nota usando self.obtener_nota_por_id(id_nota).
        Si no existe o si nuevo_titulo está vacío (.strip() == ""), retorna False.
        Si existe y los datos son válidos:
          1. Actualiza los valores de 'titulo' y 'contenido' de esa nota.
          2. Guarda los cambios llamando a storage.guardar_notas(self.notas, self.ruta_archivo).
          3. Retorna True.
        """
        # TODO: Implementa la actualización de la nota
        nota = self.obtener_nota_por_id(id_nota)
        if not nota or not nuevo_titulo.strip():
            return False
        else:
            nota["titulo"] = nuevo_titulo.strip()
            nota["contenido"] = nuevo_contenido
            return self._guardar()


    # ==========================================
    # RETO 4: ELIMINAR NOTA (DELETE)
    # ==========================================
    def eliminar_nota(self, id_nota: int) -> bool:
        """
        Busca la nota por id_nota.
        Si existe:
          1. Remueve la nota de self.notas.
          2. Guarda la lista actualizada llamando a storage.guardar_notas(self.notas, self.ruta_archivo).
          3. Retorna True.
        Si no existe la nota, retorna False.
        """
        # TODO: Implementa la eliminación segura
        nota = self.obtener_nota_por_id(id_nota)
        if nota:
            self.notas.remove(nota)
            if self._guardar():
                return True
            else: 
                return False
        else:
            return False


#── Sem 3 - Día 1 ────────────────────────────────────────────────────────
    def _guardar(self) -> bool:
        return storage.guardar_notas(self.notas, self.ruta_archivo)
    # Para centralizar la llamada a storage, así ningún otro método (ni la UI) tendrá que repetir esa llamada.

    def obtener_notas(self) -> List[Dict]:
        return self.notas
    # Método de lectura limpio, así preparamos la transición para que la UI deje de leer el atributo interno directamente.


#── Sem 3 - Día 2 ────────────────────────────────────────────────────────
    def agregar_etiqueta(self, id_nota: int, etiqueta: str) -> bool:
        """
        Limpia la etiqueta con .strip(). Si queda vacía, retorna False.
        Busca la nota con self.obtener_nota_por_id(id_nota). Si la nota no existe, retorna False.
        Si la clave 'etiquetas' no existe en la nota, la inicializa como [].
        Si la etiqueta ya existe en nota['etiquetas'], retorna False (sin duplicar).
        Si es válida y nueva: la agrega, llama a self._guardar() y retorna True.
        """
        # TODO: Implementar lógica

        etiqueta_limpia = etiqueta.strip()

        if not etiqueta_limpia:
            return False

        nota = self.obtener_nota_por_id(id_nota)

        if not nota:
            return False
        if 'etiquetas' not in nota:
            nota['etiquetas'] = []
        if etiqueta_limpia in nota['etiquetas']:
            return False

        nota['etiquetas'].append(etiqueta_limpia)
        self._guardar()
        return True
            

    def eliminar_etiqueta(self, id_nota: int, etiqueta: str) -> bool:
        """
        Busca la nota por id_nota. Si no existe, no tiene la clave 'etiquetas',
        o la etiqueta no está en la lista, retorna False.
        Si existe en la lista: la remueve, llama a self._guardar() y retorna True.
        """
        # TODO: Implementar lógica

        etiqueta_limpia = etiqueta.strip()

        if not etiqueta_limpia:
            return False
        
        nota = self.obtener_nota_por_id(id_nota)
        if not nota:
            return False
        if 'etiquetas' not in nota:
            return False
        if not nota.get('etiquetas'):
            return False
        if etiqueta_limpia not in nota['etiquetas']:
            return False

        nota['etiquetas'].remove(etiqueta_limpia)
        self._guardar()
        return True


    def buscar_por_etiqueta(self, etiqueta: str) -> List[Dict]:
        """
        Limpia la etiqueta con .strip(). Si queda vacía, retorna [].
        Retorna una lista con los diccionarios de las notas que contengan
        esa etiqueta en su lista nota.get('etiquetas', []).
        """
        # TODO: Implementar lógica

        etiqueta_limpia = etiqueta.strip()
        if not etiqueta_limpia:
            return []
        
        coincidencias = [nota for nota in self.notas if etiqueta_limpia in nota.get('etiquetas', [])]
        return coincidencias
