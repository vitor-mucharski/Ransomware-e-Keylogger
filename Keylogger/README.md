# Simulação de Keylogger em Python

Esta pasta contém dois scripts que mostram como funciona um keylogger: um programa capaz de registrar as teclas digitadas no teclado, salvar em um arquivo de texto ou enviar essas informações automaticamente por e-mail.

---

## Arquivos desta pasta

```text
keylogger/
├── keylogger.py        # Captura o que é digitado e salva localmente em log.txt
└── keylogger-email.py  # Captura o que é digitado e envia por e-mail a cada 60 segundos
```

### O que cada arquivo faz

* **`keylogger.py`**:
  1. Fica escutando as teclas pressionadas no teclado usando a biblioteca `pynput`.
  2. Ignora teclas de controle que sujariam o texto, como `Shift`, `Ctrl`, `Alt` e `Caps Lock`.
  3. Formata espaços, quebras de linha (`Enter`) e apagamentos (`Backspace`), gravando tudo no arquivo `log.txt`.
  4. Ao pressionar `ESC`, encerra a captura.

* **`keylogger-email.py`**:
  1. Faz a mesma captura de teclas em memória na variável `log`.
  2. Usa um temporizador (`Timer`) que dispara a cada 60 segundos para enviar o texto capturado via servidor SMTP (Gmail) para o e-mail configurado no arquivo `.env`.
  3. Após enviar, limpa a memória para não mandar textos repetidos no próximo envio.

---

## Como executar

1. **Para testar a gravação local:**
   ```bash
   python keylogger.py
   ```
   Digite algo em qualquer janela e pressione **`ESC`** para parar. Tudo o que foi digitado estará salvo em `log.txt`.

2. **Para testar o envio por e-mail:**
   Crie um arquivo `.env` na raiz do projeto com os dados de uma conta de teste:
   ```env
   EMAIL_ORIGEM=seu_email_de_teste@gmail.com
   EMAIL_DESTINO=seu_email_de_teste@gmail.com
   SENHA_EMAIL=sua_senha_de_app
   ```
   Depois execute:
   ```bash
   python keylogger-email.py
   ```

---

## Reflexão: Como se proteger de um Keylogger

Como o keylogger trabalha silenciosamente em segundo plano observando tudo o que é digitado, a proteção envolve tanto evitar que ele seja instalado quanto dificultar a captura de senhas:

* **Ativar a Autenticação em Dois Fatores (2FA):** Mesmo que um keylogger capture sua senha digitada, o invasor não conseguirá entrar na conta sem o código temporário gerado no seu celular ou aplicativo autenticador.
* **Usar gerenciadores de senhas:** Quando você usa o preenchimento automático de um gerenciador de senhas, não precisa digitar a senha no teclado — o que impede que o keylogger capture os caracteres.
* **Antivírus e anti-malware atualizados:** Ferramentas de segurança identificam programas suspeitos que tentam monitorar o teclado ou abrir conexões ocultas para enviar dados pela internet.
* **Firewall bloqueando conexões desconhecidas:** Um firewall bem configurado ajuda a barrar programas não autorizados que tentam enviar e-mails ou pacotes de rede em segundo plano (como faz o `keylogger-email.py`).
* **Não baixar programas de fontes não confiáveis:** Keyloggers costumam vir escondidos dentro de ativadores de software, jogos pirateados ou anexos suspeitos. Baixar aplicativos apenas de lojas e sites oficiais reduz bastante esse risco.
* **Verificar programas rodando em segundo plano:** Conferir periodicamente o Gerenciador de Tarefas (ou processos ativos no Linux) ajuda a perceber processos estranhos consumindo recursos sem motivo aparente.

