"""
Gestor de múltiples archivos CSV.
"""
import json
from pathlib import Path
from typing import List, Optional, Dict
from config import DATA_DIR


class CSVManager:
    """Gestor de archivos CSV múltiples."""
    
    # Archivo que almacena la lista de CSVs disponibles
    REGISTRO_CSV = DATA_DIR / "registro_csvs.json"
    CSV_DEFAULT = "movimientos_general"
    
    def __init__(self):
        """Inicializa el gestor."""
        self._asegurar_estructura()
    
    def _asegurar_estructura(self) -> None:
        """Asegura que exista el directorio de datos y el registro."""
        DATA_DIR.mkdir(exist_ok=True)
        
        if not self.REGISTRO_CSV.exists():
            # Crear registro inicial con CSV por defecto
            self._guardar_registro([self.CSV_DEFAULT])
    
    def _cargar_registro(self) -> List[str]:
        """
        Carga la lista de CSVs registrados.
        
        Returns:
            Lista de nombres de archivos CSV (sin extensión)
        """
        try:
            with open(self.REGISTRO_CSV, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception:
            return [self.CSV_DEFAULT]
    
    def _guardar_registro(self, csvs: List[str]) -> None:
        """
        Guarda la lista de CSVs registrados.
        
        Args:
            csvs: Lista de nombres de archivos CSV
        """
        with open(self.REGISTRO_CSV, 'w', encoding='utf-8') as f:
            json.dump(csvs, f, ensure_ascii=False, indent=2)
    
    def listar_csvs(self) -> List[str]:
        """
        Lista todos los archivos CSV disponibles.
        
        Returns:
            Lista de nombres de archivos CSV
        """
        return self._cargar_registro()
    
    def crear_csv(self, nombre: str) -> bool:
        """
        Crea un nuevo archivo CSV.
        
        Args:
            nombre: Nombre del archivo (sin extensión)
            
        Returns:
            True si se creó correctamente, False en caso contrario
        """
        # Validar nombre
        if not nombre or not nombre.strip():
            return False
        
        nombre = self._limpiar_nombre(nombre)
        
        # Verificar si ya existe
        csvs = self._cargar_registro()
        if nombre in csvs:
            return False
        
        # Agregar al registro
        csvs.append(nombre)
        self._guardar_registro(csvs)
        
        # Crear el archivo vacío (se creará automáticamente al usar DataManager)
        return True
    
    def eliminar_csv(self, nombre: str) -> bool:
        """
        Elimina un archivo CSV.
        
        Args:
            nombre: Nombre del archivo (sin extensión)
            
        Returns:
            True si se eliminó correctamente, False en caso contrario
        """
        # No permitir eliminar el último archivo
        csvs = self._cargar_registro()
        if len(csvs) <= 1:
            return False
        
        # No permitir eliminar si no existe
        if nombre not in csvs:
            return False
        
        # Eliminar del registro
        csvs.remove(nombre)
        self._guardar_registro(csvs)
        
        # Eliminar archivo físico si existe
        archivo = self.obtener_ruta_csv(nombre)
        if archivo.exists():
            archivo.unlink()
        
        return True
    
    def renombrar_csv(self, nombre_actual: str, nombre_nuevo: str) -> bool:
        """
        Renombra un archivo CSV.
        
        Args:
            nombre_actual: Nombre actual del archivo
            nombre_nuevo: Nuevo nombre del archivo
            
        Returns:
            True si se renombró correctamente, False en caso contrario
        """
        nombre_nuevo = self._limpiar_nombre(nombre_nuevo)
        
        csvs = self._cargar_registro()
        
        # Validaciones
        if nombre_actual not in csvs:
            return False
        if nombre_nuevo in csvs:
            return False
        if not nombre_nuevo or not nombre_nuevo.strip():
            return False
        
        # Renombrar en el registro
        indice = csvs.index(nombre_actual)
        csvs[indice] = nombre_nuevo
        self._guardar_registro(csvs)
        
        # Renombrar archivo físico si existe
        archivo_actual = self.obtener_ruta_csv(nombre_actual)
        archivo_nuevo = self.obtener_ruta_csv(nombre_nuevo)
        
        if archivo_actual.exists():
            archivo_actual.rename(archivo_nuevo)
        
        return True
    
    def obtener_ruta_csv(self, nombre: str) -> Path:
        """
        Obtiene la ruta completa de un archivo CSV.
        
        Args:
            nombre: Nombre del archivo (sin extensión)
            
        Returns:
            Path completo al archivo CSV
        """
        return DATA_DIR / f"{nombre}.csv"
    
    def existe_csv(self, nombre: str) -> bool:
        """
        Verifica si existe un archivo CSV.
        
        Args:
            nombre: Nombre del archivo (sin extensión)
            
        Returns:
            True si existe, False en caso contrario
        """
        return nombre in self._cargar_registro()
    
    def _limpiar_nombre(self, nombre: str) -> str:
        """
        Limpia el nombre del archivo eliminando caracteres no permitidos.
        
        Args:
            nombre: Nombre a limpiar
            
        Returns:
            Nombre limpio
        """
        # Eliminar espacios al inicio/fin
        nombre = nombre.strip()
        
        # Reemplazar espacios por guiones bajos
        nombre = nombre.replace(" ", "_")
        
        # Eliminar caracteres especiales peligrosos
        caracteres_permitidos = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_-"
        nombre = "".join(c for c in nombre if c in caracteres_permitidos)
        
        return nombre
    
    def obtener_info_csv(self, nombre: str) -> Optional[Dict]:
        """
        Obtiene información sobre un archivo CSV.
        
        Args:
            nombre: Nombre del archivo
            
        Returns:
            Diccionario con información del archivo o None
        """
        if not self.existe_csv(nombre):
            return None
        
        ruta = self.obtener_ruta_csv(nombre)
        
        info = {
            "nombre": nombre,
            "ruta": str(ruta),
            "existe_fisicamente": ruta.exists(),
            "tamaño_bytes": ruta.stat().st_size if ruta.exists() else 0
        }
        
        return info