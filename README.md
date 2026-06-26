# Secure Auth & Access Monitor (EN)

A local authentication and access monitoring system developed in Python, designed to mitigate brute-force attacks and ensure compliance with cybersecurity defensive practices.

## 🛡️ Security Features & Architecture

This project was built using a defense-in-depth approach, leveraging local file persistence for comprehensive audit logging and dynamic environment pathing.

### 1. Multi-tier Lockout Mechanism (Anti-Brute Force)
The system monitors anomalous behavior during the authentication process using two distinct containment layers:
* **Local Session Layer (Rate Limiting):** If a user enters incorrect credentials 3 times within the same session, local access is suspended for **30 seconds** via `time.sleep` to block simple automation scripts.
* **Infrastructure Layer (Log Analysis):** The script scans `access_log.txt` on every login attempt. If the same local IP address accumulates **10 or more failures** within a **5-minute** window, a hard ban of **5 minutes** (300 seconds) is triggered, blocking any interaction before credentials can even be entered.

### 2. Strong Password Policy Verification
During the user registration phase, a regex analyzer validates passwords against strict mandatory criteria:
* Minimum length of 12 characters.
* At least one uppercase and one lowercase letter.
* Inclusion of numerical digits and special characters (`!@#$%^&*()-+`).

### 3. Cryptography & Audit Trails
* **Secure Hashing:** User credentials are secured in `users.txt` using the irreversible **SHA-256** hashing algorithm via `hashlib`.
* **Shoulder-Surfing Protection:** Utilizes the `getpass` library to securely mask passwords on the terminal screen during both the registration and login flows.
* **Dynamic Infrastructure Initialization:** Uses the `os.path` module to dynamically locate the script's directory (`base_dir`). If the core storage and log files (`users.txt` and `access_log.txt`) are missing, the script automatically generates them in the correct path upon execution.
* **Audit Logging:** Every system event is captured in real-time with precise timestamps (`%Y-%m-%d %H:%M:%S.%f`) and local IP address mapping for registrations, successful logins, authentication failures, and session lockouts. It ensures correct tracking by recording the active user's name before closing the session on logout.

---

## 🚀 Technologies Used

* **Python 3.x**
* **Native Libraries Only:** `hashlib`, `datetime`, `socket`, `re`, `time`, `getpass`, `os` (Ensuring maximum portability, zero external dependencies, and a clean attack surface).

---

## 🔧 Installation & Usage

1. Ensure you have Python installed on your environment.
2. Clone this repository or download the files.
3. Run the script via your terminal:
   ```bash
   python3 main.py

# Secure Auth & Access Monitor (PT-BR)

Um sistema de autenticação local e monitoramento de acesso desenvolvido em Python, projetado para mitigar ataques de força bruta (Brute-Force) e garantir a conformidade com boas práticas defensivas de segurança cibernética (Cybersecurity).

## 🛡️ Funcionalidades e Arquitetura de Segurança

Este projeto foi construído aplicando o conceito de defesa em camadas (Defense-in-Depth), utilizando persistência em arquivos locais para logs abrangentes de auditoria e caminhos dinâmicos de ambiente.

### 1. Mecanismo de Bloqueio Progressivo (Anti-Brute Force)
O sistema monitora comportamentos anômalos durante o processo de autenticação utilizando duas camadas distintas de contenção:
* **Camada de Sessão Local (Rate Limiting):** Se o usuário errar as credenciais 3 vezes dentro da mesma sessão, o acesso local é suspenso por **30 segundos** via `time.sleep` para bloquear scripts simples de automação.
* **Camada de Infraestrutura (Análise de Logs):** O script executa uma varredura no arquivo `access_log.txt` a cada tentativa de login. Caso o mesmo endereço IP local acumule **10 ou mais falhas** em um intervalo de **5 minutos**, um banimento rígido (Hard Ban) de **5 minutos** (300 segundos) é acionado, bloqueando qualquer interação antes mesmo que as credenciais possam ser inseridas.

### 2. Validação Estrita de Política de Senhas
Durante a fase de registro de novos usuários, um analisador baseado em Expressões Regulares (Regex) valida as senhas de acordo com critérios obrigatórios rígidos:
* Comprimento mínimo de 12 caracteres.
* Presença de pelo menos uma letra maiúscula e uma letra minúscula.
* Inclusão de dígitos numéricos e caracteres especiais (`!@#$%^&*()-+`).

### 3. Criptografia e Trilhas de Auditoria
* **Hashing Seguro:** As credenciais dos usuários são protegidas em `users.txt` utilizando o algoritmo de hashing irreversível **SHA-256** através da biblioteca `hashlib`.
* **Proteção contra Engenharia Social Visual (Shoulder-Surfing):** Utiliza a biblioteca `getpass` para mascarar com segurança as senhas na tela do terminal, tanto nos fluxos de cadastro quanto nos de login.
* **Inicialização Dinâmica de Infraestrutura:** Uso do módulo `os.path` para mapear dinamicamente o diretório do script (`base_dir`). Se os arquivos centrais de armazenamento e logs (`users.txt` e `access_log.txt`) estiverem ausentes, o script os gera automaticamente no caminho correto ao ser executado.
* **Logs de Auditoria:** Cada evento do sistema é capturado em tempo real com timestamps precisos (`%Y-%m-%d %H:%M:%S.%f`) e mapeamento do IP local para novos registros, logins bem-sucedidos, falhas de autenticação e bloqueios de segurança. O sistema garante o rastreamento correto registrando o nome do usuário ativo antes de encerrar a sessão no logout.

---

## 🚀 Tecnologias Utilizadas

* **Python 3.x**
* **Apenas Bibliotecas Nativas:** `hashlib`, `datetime`, `socket`, `re`, `time`, `getpass`, `os` (Garantindo portabilidade máxima, zero dependências externas e uma superfície de ataque limpa).

---

## 🔧 Instalação e Como Executar

1. Certifique-se de ter o Python instalado em seu ambiente.
2. Clone este repositório ou baixe os arquivos.
3. Execute o script através do terminal:
   ```bash
   python3 main.py