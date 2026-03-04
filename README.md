# Discord Username Scraper 👾

O **Discord Username Scraper** é uma ferramenta de terminal (CLI) construída em Python feita visando verificar de maneira automática se determinados "nomes de usuário" customizados estão ou não registrados e tomados no ecossistema do Discord.

Útil para caçadores de "Rare Nicks" (usernames de poucas letras como 3, 4 caracteres) ou pessoas que desejam testar centenas de combinações em lote até achar o nick perfeito.

---

## ⚠️ Isenção de Responsabilidade
> O Discord possui limites agressivos contra automatização (Rate Limits). Este script foi dotado de `delays` (pausas naturais entre ações automáticas) para ajudar a mitigar problemas de Rate Limit/Ban. No entanto, testar milhares de nomes compulsivamente por muitas horas e de forma constante sob sua conta privada viola possivelmente os ToS do Discord. **Use com sabedoria, consciência redobrada e tempos de delay (opção `-d`) elevados.**

## 📥 Requisitos

- Python 3.8+ instalado na máquina.
- Acesso à sua conta do Discord no Navegador (Para capturarmos seu Token de Autorização da Sessão).

## 🚀 Instalação e Funcionamento

1. Clone o repositório ou faça o download da pasta e no terminal abra-a.
2. Instale as dependências requisitadas utilizando o `pip`:

```bash
pip install -r requirements.txt
```

3. Modifique/Crie o arquivo de senhas chamado `.env` e coloque seu token (Passos detalhados em `# Como obter o Token` abaixo):

Renomeie o `.env.example` local para originar o arquivo `.env`. Edite-o usando o Bloco de Notas:
```env
DISCORD_TOKEN="COLE_O_SEU_TOKEN_DE_AUTORIZACAO_AQUI"
```

## 🔑 Como obter o Token do Discord?
O verificador não trabalha com dados de bot, mas sim emulando a tentativa verdadeira que ocorre quando o próprio usuário tenta mudar de nome pelo Aplicativo do Discord. Logo precisamos da sua `Authorization` key para o cabeçalho HTTP:

1. Acesse o [Discord Web](https://discord.com/app) em seu navegador (Google Chrome, Firefox, Edge etc).
2. Abra a janela **Inspecionar/Configurações do Desenvolvedor** do navegador apertando no teclado `F12` (ou Ctrl+Shift+I).
3. Va para a aba **Rede** (Network).
4. No mini-menu inferior do Discord clique na engrenagem de `Configurações de Usuário` ➡️ `Sua Conta` ➡️ Embaixo do Nome de Usuário clique no botão **Editar**.
5. Irá abrir um pop-up te pedindo qual Nickname você quer aderir. Escreva _qualquer coisa_ temporária e aleatória nesse campo e clique fora (Apenas para fazer o discord checar sem que você precise confirmar).
6. Olhe na Aba de REDE que você abriu na Direita. Repare num request Vermelho ou Verde apontando ao diretório `pomelo-attempt`.
7. Clique neste request `pomelo-attempt` ➡️ Procure pela janela direita a guia de **Cabeçalhos de Requisição (Request Headers)** ➡️ Ache o campo entitulado `Authorization:`
8. O conjunto de caracteres é o seu *Token*. Copie e cole inteiramente no arquivo `.env`, após `DISCORD_TOKEN=`, entre aspas duplas `" "`, sem espaços ou caracteres extras.

## 🛠️ Modos de Utilização

### 1️⃣ Menu Interativo (Recomendado)
Para a experiência mais amigável, basta rodar o script sem nenhum argumento extra!
```bash
python main.py
```
Ele abrirá um menu fazendo perguntas simples diretamente no seu terminal (quantos nicks quer testar, o tamanho do nick e a pausa do delay). Além disso, se você responder **`0`** na quantidade, o script entrará no Modo Infinito e varrerá nicks para sempre até que você aperte `Ctrl+C` para pará-lo!

### 2️⃣ Flags de Terminal (Avançado)
O script ainda permite buscas em massa via Linha de Comando de uma vez sem abrir o menu. 

| Flag | Resumido | Definição | Exemplo de Aplicação | Padrão |
|---|---|---|---|---|
| `--length` | `-l` | Quantidade exata de caracteres p/ cada palavra a ser testada | `-l 4` (Nicks de 4 letras) | `5` |
| `--count` | `-c` | Números ou rodadas de nicks o gerador testará (`0` para infinito) | `-c 100` (Verificará 100 palavras) | `10` |
| `--delay` | `-d` | Segundos para a pausa mandatória entre 1 requisição. O valor varia naturalmente nos bastidores (+0.2~0.8).| `-d 2.5` | `2.0` |
| `--type`  | `-t` | Que tipo alfabeto o gerador fará: `alpha` letras ABC, `alnum` Letras+Números, `custom` Letras, Números, Ponto `.` e Underline `_` | `-t alpha` | `alnum` |
| `--output` | `-o` | Para qual arquivo `.txt` os nomes disponiveis serão salvos.| `-o validos.txt` | `available.txt` |


### 📚 Exemplos de Comandos:

**Tentando caçar nomes de 4 letas alfanuméricos gerando cem deles**
```bash
python main.py --length 4 --count 100 --type alnum
```

**Buscando nomes raros sem números de 3 dígitos (Cuidado! Requer delay pesado)**
```bash
python main.py --length 3 --count 50 --type alpha --delay 3.5
```

## ✅ Licença
[MIT](LICENSE) para usos pedagógicos de webscraping.
