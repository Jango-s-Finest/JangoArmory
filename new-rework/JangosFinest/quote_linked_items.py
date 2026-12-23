import os
import re

# Extensões de arquivos que devem ser processadas
TARGET_EXTENSIONS = ('.cpp', '.hpp', '.h', '.json', '.txt', '.lua', '.cs')

def quote_linked_items_in_file(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()

        new_lines = []
        modified = False

        for line in lines:
            # Regex para identificar a linha e capturar o que está dentro das chaves {}
            # Funciona para linkedItems[] e respawnLinkedItems[]
            match = re.match(r'^(linkedItems|respawnLinkedItems)\[\]\s*=\s*\{([^\}]+)\};', line)
            
            if match:
                var_name = match.group(1)
                items_raw = match.group(2)
                
                # Divide os itens por vírgula e remove espaços extras
                items = [i.strip() for i in items_raw.split(',')]
                
                quoted_items = []
                for item in items:
                    # Se o item estiver vazio, pula
                    if not item:
                        quoted_items.append("")
                        continue
                    
                    # Se o item já tiver aspas no início e fim, removemos para normalizar 
                    # e depois colocamos de novo para garantir consistência
                    if item.startswith('"') and item.endswith('"'):
                        clean_item = item[1:-1]
                    else:
                        clean_item = item
                    
                    quoted_items.append(f'"{clean_item}"')
                
                # Reconstrói a linha com os itens formatados
                new_line = f'{var_name}[] = {{{", ".join(quoted_items)}}};\n'
                new_lines.append(new_line)
                modified = True
            else:
                new_lines.append(line)

        if modified:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.writelines(new_lines)
            return True
        return False

    except Exception as e:
        print(f"Erro ao processar {file_path}: {e}")
        return False

def run_reformatting():
    root_dir = os.getcwd()
    count = 0
    
    print(f"Iniciando formatação de itens em: {root_dir}")
    
    for root, dirs, files in os.walk(root_dir):
        # Ignora pastas de sistema
        if any(x in root for x in ['.git', '.vscode', '.changelog', 'temp']):
            continue
            
        for file in files:
            if file.lower().endswith(TARGET_EXTENSIONS):
                file_path = os.path.join(root, file)
                if quote_linked_items_in_file(file_path):
                    print(f"Modificado: {file_path}")
                    count += 1

    print(f"\nConcluído! Total de arquivos modificados: {count}")

if __name__ == "__main__":
    run_reformatting()