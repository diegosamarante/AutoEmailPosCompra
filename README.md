# AutoEmailPósCompra

Sistema automatizado de envio de e-mails pós-compra. Envia confirmações de pedido personalizadas para clientes após a finalização de compras.

## Funcionalidades

- ✅ Envio automático de e-mails de confirmação de pedido
- ✅ Template HTML responsivo com design profissional
- ✅ Versão texto plano do e-mail (para clientes sem suporte a HTML)
- ✅ Personalização com nome do cliente e dados do pedido
- ✅ Sistema de filas para escalabilidade (preparado para integração)
- ✅ Configuração via variáveis de ambiente (seguro)

## Estrutura do Projeto

```
AutoEmailPosCompra/
├── envio_email.py      # Arquivo principal com toda a lógica
├── config.py           # Configurações do sistema
├── .env.example        # Modelo de variáveis de ambiente
├── .gitignore          # Arquivos ignorados pelo Git
├── requirements.txt    # Dependências Python
└── README.md           # Este arquivo
```

## Instalação

### 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/AutoEmailPosCompra.git
cd AutoEmailPosCompra
```

### 2. Crie um ambiente virtual (recomendado)

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Configure as variáveis de ambiente

```bash
cp .env.example .env
```

Edite o arquivo `.env` com suas configurações:

```env
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=seu-email@exemplo.com
SMTP_PASSWORD=sua-senha-de-app
EMAIL_FROM=seu-email@exemplo.com
EMAIL_FROM_NAME=Sua Empresa
```

## Configuração do Gmail

Se você usar Gmail, siga estes passos para gerar uma senha de app:

1. Acesse [My Account](https://myaccount.google.com/security)
2. Ative a **Verificação em duas etapas**
3. Acesse **Senhas de app**
4. Gere uma nova senha de app para "E-mail"
5. Use essa senha no campo `SMTP_PASSWORD`

## Uso

### Executar teste com simulação

```bash
python envio_email.py
```

O sistema irá:
1. Solicitar os dados do cliente (e-mail, nome, número do pedido)
2. Montar o e-mail com template profissional
3. Enviar via SMTP
4. Exibir resultado do envio

### Integrar com seu sistema de pedidos

Importe a classe `EmailService` no seu código:

```python
from envio_email import EmailService

# Criar instância do serviço
email_service = EmailService()

# Enviar e-mail de confirmação
email_service.enviar_email_pedido(
    destinatario="cliente@exemplo.com",
    nome_cliente="João Silva",
    numero_pedido="12345",
    itens=[
        {"nome": "Produto A", "quantidade": 2, "preco": 29.90},
        {"nome": "Produto B", "quantidade": 1, "preco": 49.90}
    ],
    valor_total=109.70
)
```

### Escutar eventos de compra

A função `escutar_evento_compra()` está preparada para integração com:

- **Webhooks**: Receba notificações HTTP quando um pedido for criado
- **Filas de mensagens**: RabbitMQ, Redis, Amazon SQS
- **Banco de dados**: Monitore novas linhas na tabela de pedidos
- **API polling**: Consulte periodicamente sua API de pedidos

## Personalização

### Modificar o template do e-mail

Edite o método `enviar_email_pedido()` em `envio_email.py` para alterar o template HTML.

### Adicionar mais campos

Adicione novos campos no dicionário de dados do pedido conforme necessário.

## Solução de Problemas

### "Autenticação falhou"
- Verifique se o e-mail e senha estão corretos no `.env`
- Para Gmail: use uma **senha de app**, não sua senha normal
- Verifique se o SMTP está habilitado na sua conta

### "Conexão recusada"
- Verifique o `SMTP_SERVER` e `SMTP_PORT`
- Verifique se você não está bloqueado por firewall
- Alguns provedores bloqueiam portas SMTP não padrão

### "E-mail não recebido"
- Verifique a pasta de spam
- Confirme que o e-mail do destinatário está correto
- Verifique se houve erro no envio

## Contribuição

1. Fork o projeto
2. Crie uma branch (`git checkout -b feature/nova-funcionalidade`)
3. Commit suas mudanças (`git commit -m 'Adiciona nova funcionalidade'`)
4. Push para a branch (`git push origin feature/nova-funcionalidade`)
5. Abra um Pull Request

## Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

## Autor

[Seu Nome](https://github.com/seu-usuario)

---

⭐ Se este projeto foi útil, deixe uma estrela!
