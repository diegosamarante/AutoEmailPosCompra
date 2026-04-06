"""
AutoEmailPósCompra
Sistema de envio automático de e-mails após compras
"""

import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
from typing import Optional
import json

# Importar configurações
from config import (
    SMTP_SERVER,
    SMTP_PORT,
    SMTP_USERNAME,
    SMTP_PASSWORD,
    EMAIL_FROM,
    EMAIL_FROM_NAME
)


class EmailService:
    """Serviço de envio de e-mails via SMTP"""

    def __init__(self):
        self.smtp_server = SMTP_SERVER
        self.smtp_port = SMTP_PORT
        self.username = SMTP_USERNAME
        self.password = SMTP_PASSWORD
        self.email_from = EMAIL_FROM
        self.email_from_name = EMAIL_FROM_NAME

    def conectar_smtp(self) -> smtplib.SMTP:
        """Estabelece conexão com servidor SMTP"""
        try:
            server = smtplib.SMTP(self.smtp_server, self.smtp_port)
            server.starttls()
            server.login(self.username, self.password)
            return server
        except Exception as e:
            print(f"Erro ao conectar ao servidor SMTP: {e}")
            raise

    def montar_email(
        self,
        destinatario: str,
        assunto: str,
        corpo_html: str,
        corpo_texto: Optional[str] = None
    ) -> MIMEMultipart:
        """Monta o e-mail com múltiplos formatos (HTML e texto)"""
        msg = MIMEMultipart('alternative')
        msg['Subject'] = assunto
        msg['From'] = f"{self.email_from_name} <{self.email_from}>"
        msg['To'] = destinatario

        # Versão texto plano
        if corpo_texto:
            part1 = MIMEText(corpo_texto, 'plain')
            msg.attach(part1)

        # Versão HTML
        part2 = MIMEText(corpo_html, 'html')
        msg.attach(part2)

        return msg

    def enviar_email(self, msg: MIMEMultipart) -> bool:
        """Envia o e-mail"""
        try:
            with self.conectar_smtp() as server:
                server.send_message(msg)
            print(f"E-mail enviado com sucesso para {msg['To']}")
            return True
        except Exception as e:
            print(f"Erro ao enviar e-mail: {e}")
            return False

    def enviar_email_pedido(
        self,
        destinatario: str,
        nome_cliente: str,
        numero_pedido: str,
        itens: list,
        valor_total: float
    ) -> bool:
        """Envia e-mail de confirmação de pedido"""

        # Montar lista de itens em HTML
        lista_itens = ""
        for item in itens:
            lista_itens += f"""
            <tr>
                <td>{item['nome']}</td>
                <td>{item['quantidade']}</td>
                <td>R$ {item['preco']:.2f}</td>
            </tr>
            """

        assunto = f"Confirmação de Pedido #{numero_pedido}"

        corpo_html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="UTF-8">
            <style>
                body {{ font-family: Arial, sans-serif; line-height: 1.6; color: #333; }}
                .container {{ max-width: 600px; margin: 0 auto; padding: 20px; }}
                .header {{ background-color: #4CAF50; color: white; padding: 20px; text-align: center; }}
                .content {{ padding: 20px; background-color: #f9f9f9; }}
                table {{ width: 100%; border-collapse: collapse; margin: 20px 0; }}
                th, td {{ padding: 12px; text-align: left; border-bottom: 1px solid #ddd; }}
                th {{ background-color: #4CAF50; color: white; }}
                .total {{ font-size: 18px; font-weight: bold; color: #4CAF50; }}
                .footer {{ text-align: center; padding: 20px; color: #666; font-size: 12px; }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <h1>Pedido Confirmado!</h1>
                </div>
                <div class="content">
                    <p>Olá, <strong>{nome_cliente}</strong>!</p>
                    <p>Seu pedido <strong>#{numero_pedido}</strong> foi confirmado com sucesso!</p>
                    <p>Data: {datetime.now().strftime('%d/%m/%Y às %H:%M')}</p>

                    <h3>Resumo do Pedido:</h3>
                    <table>
                        <tr>
                            <th>Produto</th>
                            <th>Qtd</th>
                            <th>Preço</th>
                        </tr>
                        {lista_itens}
                    </table>

                    <p class="total">Total: R$ {valor_total:.2f}</p>

                    <p>Obrigado por sua compra! Em breve você receberá mais informações sobre o envio.</p>
                </div>
                <div class="footer">
                    <p>{self.email_from_name} - Sua loja de confiança</p>
                </div>
            </div>
        </body>
        </html>
        """

        corpo_texto = f"""
        Olá {nome_cliente}!

        Seu pedido #{numero_pedido} foi confirmado!

        Itens do pedido:
        """

        for item in itens:
            corpo_texto += f"- {item['nome']} x{item['quantidade']}: R$ {item['preco']:.2f}\n"

        corpo_texto += f"""
        Total: R$ {valor_total:.2f}

        Obrigado por sua compra!

        {self.email_from_name}
        """

        msg = self.montar_email(destinatario, assunto, corpo_html, corpo_texto)
        return self.enviar_email(msg)


def simular_evento_compra():
    """
    Simula um evento de compra para testar o sistema
    """
    print("=" * 50)
    print("SIMULAÇÃO DE EVENTO DE COMPRA")
    print("=" * 50)

    # Dados simulados de compra
    dados_compra = {
        "email_cliente": input("Digite o e-mail do cliente: "),
        "nome_cliente": input("Digite o nome do cliente: "),
        "numero_pedido": input("Digite o número do pedido: "),
        "itens": [
            {
                "nome": "Produto Exemplo 1",
                "quantidade": 2,
                "preco": 29.90
            },
            {
                "nome": "Produto Exemplo 2",
                "quantidade": 1,
                "preco": 49.90
            }
        ],
        "valor_total": 109.70
    }

    return dados_compra


def escutar_evento_compra():
    """
    Função para escutar eventos de compra (para integração futura)
    Esta função seria chamada quando um novo pedido é criado no sistema
    """
    print("Sistema ouvindo eventos de compra...")

    # Aqui você implementaria a lógica para escutar eventos
    # Por exemplo:
    # - Webhook endpoint
    # - Fila de mensagens (RabbitMQ, Redis, etc.)
    # - Monitoramento de banco de dados
    # - API polling

    print("Para testar, chame a função simular_evento_compra()")
    print("Ou integre com seu sistema de pedidos.")


def main():
    """Função principal"""
    print("\n" + "=" * 50)
    print("AutoEmailPósCompra - Sistema de Envio de E-mails")
    print("=" * 50 + "\n")

    # Simular uma compra
    print("Deseja simular uma compra? (s/n): ", end="")
    resposta = input().lower()

    if resposta == 's':
        dados_compra = simular_evento_compra()

        # Criar serviço de e-mail
        email_service = EmailService()

        # Enviar e-mail de confirmação
        sucesso = email_service.enviar_email_pedido(
            destinatario=dados_compra["email_cliente"],
            nome_cliente=dados_compra["nome_cliente"],
            numero_pedido=dados_compra["numero_pedido"],
            itens=dados_compra["itens"],
            valor_total=dados_compra["valor_total"]
        )

        if sucesso:
            print("\n✅ E-mail enviado com sucesso!")
        else:
            print("\n❌ Falha ao enviar e-mail. Verifique as configurações.")
    else:
        escutar_evento_compra()


if __name__ == "__main__":
    main()
