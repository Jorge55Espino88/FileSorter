import os
import shutil

def create_folder(path:str,extension:str):
    """Creaates a folder that is named after the extension of the file passed in"""
    folder_name = extension[1:] #Evitar el punto
    folder_path = os.path.join(path,folder_name)

    if not os.path.exists(folder_path):
        os.makedirs(folder_path)

    return folder_path


def sort_files(source_path: str):
    """Sort files based on a given path using categorical mapping and an os.walk shield"""

    # 1. Mapa de categorías limpio (Evitamos llenar la PC con 40 carpetas de extensiones)
    extension_map = {
        ".jpg": "Images", ".jpeg": "Images", ".png": "Images", ".gif": "Images",
        ".pdf": "Documents", ".docx": "Documents", ".xlsx": "Documents", ".txt": "Documents", ".csv": "Documents",
        ".zip": "Compressed", ".rar": "Compressed"
    }

    # Lista de carpetas protegidas que os.walk NO debe explorar internamente
    protected_folders = ["Images", "Documents", "Compressed", "Others"]

    # 2. Iteración recursiva por el árbol de directorios
    for root_dir, sub_dir, filenames in os.walk(source_path):

        # 🛡️ ¡EL ESCUDO PROTECTOR!
        # Modificamos la lista de subdirectorios en tiempo real.
        # Esto le dice a os.walk: "No entres a revisar lo que ya organizamos"
        sub_dir[:] = [d for d in sub_dir if d not in protected_folders]

        for filename in filenames:
            file_path: str = os.path.join(root_dir, filename)
            extension: str = os.path.splitext(filename)[1].lower()

            if extension:
                # 3. Asignamos la carpeta correcta según la extensión
                if extension in extension_map:
                    target_folder_name = extension_map[extension]
                else:
                    target_folder_name = "Others"

                # 4. Creamos la carpeta de destino directamente en la raíz
                target_folder = os.path.join(source_path, target_folder_name)
                if not os.path.exists(target_folder):
                    os.makedirs(target_folder)

                target_path: str = os.path.join(target_folder, filename)

                # 5. Mudanza segura sin morderse la cola
                if file_path != target_path:
                    shutil.move(file_path, target_path)
                    print(f"🚚 Moved: {filename} -> {target_folder_name}/")


def remove_empty_folders(source_path: str):
    """Remove all empty folders from inside the directory"""
    for root_dir, sub_dir, filenames in os.walk(source_path, topdown=False):
        for current_dir in sub_dir:
            folder_path: str = os.path.join(root_dir, current_dir)

            # Si la carpeta quedó vacía tras la mudanza, la borramos
            if not os.listdir(folder_path):
                os.rmdir(folder_path)
                print(f"🧹 Removed empty folder: {current_dir}")


def main():
    user_input = input("Please provide a file path to sort: ")

    if os.path.exists(path=user_input):
        sort_files(user_input)
        remove_empty_folders(user_input)
        print("🎉 Files sorted and empty folders cleaned successfully!")
    else:
        print("❌ Invalid path, please provide a valid path")



if __name__ == '__main__':
    main()
"""
os.walk() es una función del módulo estándar os en Python utilizada para generar los nombres de archivos y directorios en un árbol de directorios de forma recursiva.  Funciona como un generador que produce una tupla de tres elementos para cada directorio visitado: ruta del directorio actual (dirpath), lista de subdirectorios (dirnames) y lista de archivos (filenames). 

os.path.splitext() es un método de la biblioteca estándar de Python que divide una ruta de archivo en una tupla de dos elementos: (raíz, extensión).  Este método busca el último punto (.) en el nombre del archivo para separar el nombre base de su extensión, ignorando los puntos que puedan existir en las rutas de directorio. 

La función siempre devuelve una tupla (root, ext), donde ext incluye el punto inicial (ej. .txt) o es una cadena vacía si no hay extensión. 
"""