import os
import re

# O padrão agora é mais robusto e captura o nome do arquivo (.paa)
# Ele busca por: "Jangos_Airborne_Armours_1\data\Textures\NOME_DO_ARQUIVO.paa"
pattern = r'"Jangos_Airborne_Armours_1\\data\\Textures\\([^"]+)"'

# Extensões de arquivos que devem ser processadas
TARGET_EXTENSIONS = ('.cpp')

def restructure_files():
    root_dir = os.getcwd()
    files_changed = 0
    
    print(f"Iniciando reestruturação em: {root_dir}")
    
    for root, dirs, files in os.walk(root_dir):
        # Ignorar pastas de sistema e cache
        if any(x in root for x in ['.git', '.vscode', '.changelog', 'temp']):
            continue
            
        for file in files:
            if file.lower().endswith(TARGET_EXTENSIONS):
                file_path = os.path.join(root, file)
                
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                    
                    # Usamos uma função lambda para a substituição
                    # Isso evita problemas com escapes de barras invertidas (\)
                    if re.search(pattern, content):
                        def replace_match(match):
                            filename = match.group(1)
                            # Retorna o formato desejado: QPATHTOEF(airborne_armours_1,data\textures\arquivo.paa)
                            return f"QPATHTOEF(airborne_armours_1,data\\textures\\{filename})"
                        
                        new_content = re.sub(pattern, replace_match, content)
                        
                        with open(file_path, 'w', encoding='utf-8') as f:
                            f.write(new_content)
                        
                        print(f"Modificado: {file_path}")
                        files_changed += 1
                except Exception as e:
                    print(f"Erro ao processar {file_path}: {e}")

    print(f"\nConcluído! Total de arquivos modificados: {files_changed}")

if __name__ == "__main__":
    restructure_files()