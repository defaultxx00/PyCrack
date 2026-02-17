import os
import subprocess
import threading

# Configurações de Cores (Estética Preto e Neon Vermelho)
RED = '\033[91m'
BOLD = '\033[1m'
RESET = '\033[0m'

def executar_aircrack(wordlist, alvo_cap):
    """Lança uma instância individual do aircrack-ng."""
    print(f"{RED}[+]{RESET} Iniciando ataque com: {BOLD}{os.path.basename(wordlist)}{RESET}")
    
    # Comando: aircrack-ng -w wordlist arquivo.cap
    # O stdout/stderr são omitidos para não poluir o terminal, 
    # mas você pode remover o 'capture_output' para ver o progresso real.
    comando = ["aircrack-ng", "-w", wordlist, alvo_cap]
    
    try:
        processo = subprocess.run(comando, capture_output=True, text=True)
        
        # Verifica se a senha foi encontrada no output do aircrack
        if "KEY FOUND!" in processo.stdout:
            print(f"\n{RED}{'='*50}")
            print(f"{BOLD}!!! SENHA ENCONTRADA NA WORDLIST: {wordlist} !!!")
            print(f"{processo.stdout}")
            print(f"{'='*50}{RESET}\n")
    except Exception as e:
        print(f"{RED}[!] Erro ao processar {wordlist}: {e}{RESET}")

def main():
    print(f"{RED}{BOLD}--- MULTI-AIRCRACK WRAPPER ---{RESET}")
    
    # Inputs do usuário
    pasta_wordlists = input(f"{RED}Caminho da pasta de wordlists: {RESET}").strip()
    arquivo_cap = input(f"{RED}Caminho do arquivo .cap (alvo): {RESET}").strip()

    # Listar arquivos na pasta
    if not os.path.isdir(pasta_wordlists):
        print(f"{RED}[!] Pasta não encontrada.{RESET}")
        return

    arquivos = [os.path.join(pasta_wordlists, f) for f in os.listdir(pasta_wordlists) 
                if f.endswith(('.txt', '.lst'))]

    if not arquivos:
        print(f"{RED}[!] Nenhuma wordlist encontrada na pasta.{RESET}")
        return

    print(f"{RED}[*] Encontradas {len(arquivos)} wordlists. Iniciando threads...{RESET}\n")

    threads = []
    
    # Criando uma thread para cada wordlist encontrada
    for caminho_w in arquivos:
        t = threading.Thread(target=executar_aircrack, args=(caminho_w, arquivo_cap))
        threads.append(t)
        t.start()

    # Aguardar todas as wordlists terminarem
    for t in threads:
        t.join()

    print(f"\n{RED}[*] Processamento de todas as wordlists concluído.{RESET}")

if __name__ == "__main__":
    main()