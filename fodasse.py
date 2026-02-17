import os
import subprocess
import threading
import time

# Estética Neon Vermelho
RED = '\033[91m'
BOLD = '\033[1m'
RESET = '\033[0m'

def monitorar_saida(processo, nome_wl, desktop_path):
    """Monitora a saída de um processo aircrack em tempo real."""
    # Lê a saída linha por linha
    for linha in iter(processo.stdout.readline, ""):
        if "KEY FOUND!" in linha:
            senha = linha.strip()
            msg = f"\n{RED}{'#'*50}\n[!!!] SENHA ENCONTRADA: {senha}\nWORDLIST: {nome_wl}\n{'#'*50}{RESET}\n"
            print(msg)
            
            # Salva na Área de Trabalho
            caminho_log = os.path.join(desktop_path, "senha_encontrada.txt")
            with open(caminho_log, "w") as f:
                f.write(f"Sucesso!\nArquivo: {nome_wl}\nResultado: {senha}\nData: {time.ctime()}")
            
            print(f"{RED}[+] Resultado salvo em: {caminho_log}{RESET}")
            # Tenta encerrar o script após encontrar
            os._exit(0) 

def main():
    print(f"{RED}{BOLD}=== MULTI-AIRCRACKER V3 (VIGIA) ==={RESET}")
    
    # Caminhos
    pasta_wl = input(f"{RED}Pasta das Wordlists: {RESET}").strip()
    arquivo_cap = input(f"{RED}Arquivo .cap Alvo: {RESET}").strip()
    # No Kali, a área de trabalho geralmente é /home/kali/Desktop
    desktop = os.path.join(os.path.expanduser("~"), "Desktop")

    if not os.path.exists(arquivo_cap):
        print(f"{RED}[!] Arquivo .cap não encontrado.{RESET}")
        return

    wordlists = [os.path.join(pasta_wl, f) for f in os.listdir(pasta_wl) if os.path.isfile(os.path.join(pasta_wl, f))]

    print(f"\n{RED}[*] Iniciando {len(wordlists)} frentes de ataque simultâneas...{RESET}")

    for wl in wordlists:
        print(f"{RED}[+] Rodando: {os.path.basename(wl)}{RESET}")
        
        # Inicia o processo com PIPE para o Python conseguir ler o texto dele
        p = subprocess.Popen(
            ["aircrack-ng", "-w", wl, arquivo_cap],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1
        )
        
        # Cria uma thread para monitorar esse processo específico sem travar o loop
        t = threading.Thread(target=monitorar_saida, args=(p, wl, desktop))
        t.daemon = True
        t.start()

    print(f"\n{RED}{BOLD}[!] AGUARDANDO RESULTADOS EM SEGUNDO PLANO...{RESET}")
    print(f"{RED}[*] Se a senha for achada, um arquivo surgirá na sua Área de Trabalho.{RESET}")

    try:
        while True:
            time.sleep(1) # Mantém o script pai vivo
    except KeyboardInterrupt:
        print(f"\n{RED}[!] Abortado pelo usuário.{RESET}")

if __name__ == "__main__":
    main()