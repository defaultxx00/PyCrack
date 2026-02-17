import os
import subprocess
import threading

# Cores Neon Vermelho para o seu Setup
RED = '\033[91m'
BOLD = '\033[1m'
RESET = '\033[0m'

def rodar_aircrack(wordlist, arquivo_cap):
    """Executa o comando real do aircrack-ng em paralelo"""
    print(f"{RED}[*] Testando agora: {os.path.basename(wordlist)}{RESET}")
    
    # O comando que o Python vai 'digitar' no seu terminal:
    # aircrack-ng -w /caminho/lista.txt /caminho/alvo.cap
    comando = ["aircrack-ng", "-w", wordlist, arquivo_cap]
    
    try:
        # Executa e captura a saída
        processo = subprocess.run(comando, capture_output=True, text=True)
        
        # Se a senha for encontrada, o aircrack solta essa frase:
        if "KEY FOUND!" in processo.stdout:
            print(f"\n{RED}{'#'*60}")
            print(f"{BOLD}SUCESSO NA WORDLIST: {wordlist}")
            # Extrai a linha da chave para você
            for linha in processo.stdout.split('\n'):
                if "KEY FOUND!" in linha:
                    print(f"RESULTADO: {linha}")
            print(f"{'#'*60}{RESET}\n")
            
    except Exception as e:
        print(f"{RED}[!] Erro crítico na thread: {e}{RESET}")

def main():
    print(f"{RED}{BOLD}=== MULTI-AIRCRACKER PARALLEL v2 ==={RESET}")
    
    # No Kali, use caminhos como: /home/user/Documents/wordlists/
    pasta = input(f"{RED}Pasta das Wordlists: {RESET}").strip()
    cap = input(f"{RED}Arquivo .cap Alvo: {RESET}").strip()

    if not os.path.exists(cap):
        print(f"{RED}[!] Arquivo .cap não encontrado!{RESET}")
        return

    # Pega todos os arquivos da pasta
    listas = [os.path.join(pasta, f) for f in os.listdir(pasta) if os.path.isfile(os.path.join(pasta, f))]

    threads = []
    for wl in listas:
        # Criando o 'operário' para cada wordlist
        t = threading.Thread(target=rodar_aircrack, args=(wl, cap))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    print(f"\n{RED}[+] Varredura completa em todas as listas.{RESET}")

if __name__ == "__main__":
    main()