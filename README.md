# Simulação Prática de Malwares em Python e Estratégias de Defesa

Este repositório documenta um laboratório prático de cibersegurança desenvolvido em Python para compreender, na prática, a mecânica interna de **Ransomwares** e **Keyloggers** em ambiente controlado, acompanhado de uma análise técnica sobre detecção, prevenção e mitigação (*Blue Team*).

> **Aviso Legal e Ético:** Todo o código contido neste projeto foi desenvolvido exclusivamente para fins educacionais e de pesquisa defensiva em máquinas virtuais isoladas. O uso dessas técnicas em sistemas sem autorização explícita é ilegal e antiético.

---

## Arquitetura do Repositório

```text
simulacao-malware-python/
├── ransomware/
│   ├── gerar_arquivos_teste.py  # Popula a pasta sandbox com arquivos fictícios
│   ├── criptografar.py          # Simula o bloqueio por criptografia simétrica (Fernet)
│   ├── descriptografar.py       # Restaura os arquivos utilizando a chave gerada
│   └── sandbox_arquivos/        # Diretório isolado de execução segura
├── keylogger/
│   ├── keylogger_local.py       # Captura de eventos de teclado com buffer em memória
│   ├── keylogger_email.py       # Captura com exfiltração automatizada via SMTP/TLS
│   └── logs/                    # Saída local ignorada pelo controle de versão
├── .env.example                 # Modelo de configuração de variáveis de ambiente
├── .gitignore                   # Proteção contra vazamento de chaves, logs e segredos
└── requirements.txt             # Dependências Python do laboratório

