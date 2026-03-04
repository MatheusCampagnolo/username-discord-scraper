import argparse
import random
import string
import requests
import time
import sys
import os
from dotenv import load_dotenv

# Carrega varíaveis de ambiente do arquivo .env
load_dotenv()

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")

if not DISCORD_TOKEN:
    print("[X] Erro: Token do Discord não encontrado.")
    print("Por favor, renomeie o '.env.example' para '.env' e insira o seu token de autorização.")
    sys.exit(1)

# Endpoint fornecido para testar usernames
URL = "https://discord.com/api/v9/users/@me/pomelo-attempt"

# Headers do Discord extraídos via DevTools
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:148.0) Gecko/20100101 Firefox/148.0",
    "Accept": "*/*",
    "Accept-Language": "pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7",
    "Content-Type": "application/json",
    "Authorization": DISCORD_TOKEN,
    "Origin": "https://discord.com",
    "Connection": "keep-alive",
    "Referer": "https://discord.com/channels/@me",
}

def generate_random_username(length, char_type):
    """Gera usernames aleatorios com as regras estabelecidas."""
    if char_type == 'alpha':
        chars = string.ascii_lowercase
    elif char_type == 'alnum':
        chars = string.ascii_lowercase + string.digits
    elif char_type == 'custom':
        # Pode incluir . ou _ caso queira nicks mais formatados
        chars = string.ascii_lowercase + string.digits + "._"
    else:
        chars = string.ascii_lowercase

    # Username de Discord não pode começar com ponto
    first_char = random.choice(string.ascii_lowercase)
    remaining_chars = "".join(random.choice(chars) for _ in range(length - 1))
    return first_char + remaining_chars

def check_username(username):
    """Realiza um POST para a API do Discord para checar disponibilidade."""
    data = {"username": username}

    try:
        response = requests.post(URL, headers=HEADERS, json=data, timeout=10)
        
        # Verifica Rate Limit (HTTP 429 - Too Many Requests)
        if response.status_code == 429:
            retry_after = response.json().get('retry_after', 5)
            print(f"[!] Rate limit atingido. Pausando por {retry_after} segundos...")
            time.sleep(retry_after + 1)
            # Tenta de novo apos pausa recursivamente
            return check_username(username)

        response.raise_for_status()
        result = response.json()
        
        # O Discord retorna "taken": true se já estiver em uso / false se livre
        return not result.get("taken", True)
    
    except requests.exceptions.HTTPError as e:
         if response.status_code == 401:
             print("[X] Erro 401 Unauthorized: Provavelmente seu Token é inválido, expirou ou não corresponde a uma conta real autorizada a fazer isso.")
             sys.exit(1)
         elif response.status_code == 400:
             print(f"[X] Erro 400 Bad Request: O nome '{username}' é invalido pro discord (Pequeno demais ou tem caracteres sujos). Panejando pro proximo...")
             return False
         else:
             print(f"\n[X] Erro HTTP ao checar {username}: {e}")
             return False
    except requests.exceptions.RequestException as e:
        print(f"\n[X] Erro de rede ao checar {username}: {e}")
        return False

def interactive_menu():
    print("\n--- Discord Username Scraper - Menu Interativo ---")
    
    try:
        count_str = input("1. Quantos nicks deseja testar? (Digite '0' para Infinito): ").strip()
        count = int(count_str) if count_str else 10
    except ValueError:
        count = 10
        
    try:
        length_str = input("2. Qual o tamanho do nick? (Ex: 4, 5. Min 2, Max 32) [padrão: 5]: ").strip()
        length = int(length_str) if length_str else 5
    except ValueError:
        length = 5
        
    print("\n3. Qual padrão de busca deseja usar?")
    print("   1 - Apenas Letras (Ex: abcd)")
    print("   2 - Letras e Números (Ex: a1b2)")
    print("   3 - Customizado (Letras, Números, Ponto e Sublinhado)")
    type_choice = input("Escolha (1/2/3) [padrão: 2]: ").strip()
    
    if type_choice == '1':
        char_type = 'alpha'
    elif type_choice == '3':
        char_type = 'custom'
    else:
        char_type = 'alnum'
        
    try:
        delay_str = input("\n4. Qual o delay entre as checagens em segundos? (Recomendado 2.0+) [padrão: 2.0]: ").strip()
        delay = float(delay_str) if delay_str else 2.0
    except ValueError:
        delay = 2.0
        
    output = input("\n5. Nome do arquivo p/ salvar (padrão: available.txt): ").strip()
    if not output:
        output = "available.txt"
        
    return length, count, delay, char_type, output

def main():
    # Se o usuario rodou sem nada `python main.py`, acionamos o menu interativo
    if len(sys.argv) > 1:
        parser = argparse.ArgumentParser(description="Discord Username Scraper - Verifica nicks disponíveis autonomamente.")
        
        parser.add_argument("-l", "--length", type=int, default=5, help="Tamanho do username gerado (ex: 4). Min: 2, Max: 32.")
        parser.add_argument("-c", "--count", type=int, default=10, help="Quantidade de usernames a testar (Digite 0 para Infinito).")
        parser.add_argument("-d", "--delay", type=float, default=2.0, help="Espera entre checagens em segundos (Recomendado 2.0+).")
        parser.add_argument("-t", "--type", type=str, choices=['alpha', 'alnum', 'custom'], default='alnum', help="Tipo dos caracteres gerados.")
        parser.add_argument("-o", "--output", type=str, default="available.txt", help="Arquivo txt p/ salvar os nicks disponíveis.")
        
        args = parser.parse_args()
        length = args.length
        count = args.count if args.count > 0 else 0
        delay = args.delay
        char_type = args.type
        output = args.output
    else:
        length, count, delay, char_type, output = interactive_menu()

    if length < 2 or length > 32:
        print("[X] O Discord só aceita nicks de 2 até 32 caracteres.")
        sys.exit(1)

    print("\n" + "=" * 50)
    print(f"[*] Modo: {'Infinito (Até Ctrl+C)' if count == 0 else f'Sorteio de {count} nicks'} | Tamanho: {length} | Padrão: {char_type}")
    print(f"[*] Delay configurado: {delay}s (Proteção Anti-RateLimit)")
    print(f"[*] Output file: {output}")
    print("=" * 50)
    print("Iniciando varredura...\n")

    available_count = 0
    i = 0

    try:
        # Abrimos o arquivo de out em append p/ n excluir buscas passadas
        with open(output, "a") as f:
            while True:
                if count != 0 and i >= count:
                    break
                    
                username = generate_random_username(length, char_type)
                
                progress = f"[{i+1}/{count}]" if count != 0 else f"[{i+1}/∞]"
                print(f"{progress} Checando: {username: <15}", end="", flush=True)

                is_available = check_username(username)
                
                if is_available:
                    print(" -> [VERDE] DISPONÍVEL!")
                    f.write(f"{username}\n")
                    f.flush() # Salva imediatamente
                    available_count += 1
                else:
                    print(" -> [Vermelho] Usado.")
                
                # Pulamos o delay caso seja a ultima execucao util possivel
                if count == 0 or i < count - 1:
                    delay_variado = delay + random.uniform(0.1, 0.8) # Jitterzinho natural
                    time.sleep(delay_variado)
                
                i += 1

    except KeyboardInterrupt:
        print("\n\n[!] Varredura Manualmente Interrompida Cedo (Ctrl+C).")
    finally:
        print("\n" + "=" * 50)
        print(f"[*] Varredura Finalizada.")
        print(f"[*] Nicks Disponíveis Encontrados: {available_count}")
        print(f"[*] Resultados salvos em: {output}")
        print("=" * 50)


if __name__ == "__main__":
    main()
