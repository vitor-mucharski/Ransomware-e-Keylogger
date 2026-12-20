# Simulação de Ransomware em Python

Esta pasta contém os scripts que demonstram como um ransomware funciona na prática: ele localiza arquivos em um diretório, bloqueia o conteúdo usando criptografia, deixa uma mensagem de aviso e, com a chave correta, permite restaurar tudo ao estado original.

---

## Arquivos desta pasta

```text
ransomware/
├── script.py           # Gera a chave, criptografa os arquivos e cria a nota de resgate
├── descriptografar.py  # Usa a chave gerada para restaurar os arquivos originais
└── arquivos_teste/     # Pasta com arquivos .txt de exemplo usados na simulação
```

### O que cada arquivo faz

* **`script.py`**:
  1. Cria uma chave aleatória usando a biblioteca `cryptography` (`Fernet`) e salva no arquivo `chave.key`.
  2. Percorre a pasta `arquivos_teste/` procurando arquivos `.txt`.
  3. Lê o conteúdo de cada arquivo, transforma em dados criptografados e salva por cima do original.
  4. Cria o arquivo `LEIA ISSO.txt` dentro da pasta simulando o bilhete de resgate.

* **`descriptografar.py`**:
  1. Lê a chave salva em `chave.key`.
  2. Percorre novamente a pasta `arquivos_teste/` (ignorando o `LEIA ISSO.txt`).
  3. Descriptografa cada arquivo `.txt`, devolvendo o texto original, e apaga a mensagem de resgate.

---

## Como executar

1. Crie uma pasta chamada `arquivos_teste` dentro de `ransomware/` e coloque alguns arquivos `.txt` com textos qualquer dentro dela.
2. Execute o script de criptografia:
   ```bash
   python script.py
   ```
3. Abra os arquivos `.txt` dentro de `arquivos_teste/` para ver o conteúdo embaralhado e a nota `LEIA ISSO.txt`.
4. Para recuperar os textos originais, execute:
   ```bash
   python descriptografar.py
   ```

---

## Reflexão: Como se proteger de um Ransomware

Observando como o código funciona, fica claro que o objetivo do ransomware é tornar os arquivos inacessíveis e pressionar a vítima a pagar pelo resgate. As principais formas de evitar esse tipo de ataque são:

* **Fazer backups frequentes (cópia de segurança):** É a defesa mais eficiente. Manter cópias dos arquivos importantes em um HD externo desconectado ou na nuvem garante que, mesmo se o computador for infectado, os dados possam ser recuperados sem depender dos invasores.
* **Cuidado com e-mails e links suspeitos (*Phishing*):** A maioria dos ransomwares entra no computador por meio de anexos falsos (notas fiscais, boletos, currículos) ou downloads piratas. Desconfiar de remetentes desconhecidos evita a execução inicial do arquivo malicioso.
* **Manter sistema e programas atualizados:** Atualizações do Windows, Linux e navegadores corrigem falhas de segurança que malwares usam para se espalhar automaticamente pela rede.
* **Usar antivírus e firewall ativos:** Antivírus modernos conseguem identificar quando um programa desconhecido começa a alterar vários arquivos ao mesmo tempo e bloqueiam a ação antes que tudo seja criptografado.
* **Evitar usar conta de administrador no dia a dia:** Usar uma conta de usuário comum limita o que um programa malicioso consegue acessar e modificar no sistema.

```

