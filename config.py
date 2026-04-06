"""
Configurações do sistema AutoEmailPósCompra
Carrega variáveis de ambiente para conexão SMTP
"""

import os
from dotenv import load_dotenv

# Carregar variáveis de ambiente do arquivo .env
load_dotenv()

# Configurações do servidor SMTP
SMTP_SERVER = os.getenv("SMTP_SERVER", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
SMTP_USERNAME = os.getenv("SMTP_USERNAME", "")
SMTP_PASSWORD = os.getenv("SMTP_PASSWORD", "")

# Configurações do e-mail
EMAIL_FROM = os.getenv("EMAIL_FROM", "")
EMAIL_FROM_NAME = os.getenv("EMAIL_FROM_NAME", "AutoEmail Pós Compra")

# Validação básica
def validar_configuracoes():
    """Valida se as configurações obrigatórias estão presentes"""
    erros = []

    if not SMTP_USERNAME:
        erros.append("SMTP_USERNAME não configurado")

    if not SMTP_PASSWORD:
        erros.append("SMTP_PASSWORD não configurado")

    if not EMAIL_FROM:
        erros.append("EMAIL_FROM não configurado")

    if erros:
        print("⚠️  Configurações pendentes:")
        for erro in erros:
            print(f"   - {erro}")
        print("\n📝 Copie o arquivo .env.example para .env e preencha as configurações.")
        return False

    return True

# Validação ao importar
if not validar_configuracoes():
    print("=" * 50)
    print("⚠️  AVISO: Configurações incompletas!")
    print("=" * 50)
