# Estudo de Ransomware e Keylogger com Python

Projeto educacional desenvolvido como parte dos desafios da DIO. O objetivo é compreender, documentar e demonstrar conceitos relacionados a ransomware e keylogger, explorando também medidas de prevenção e defesa na segurança da informação.

## Objetivos

- Entender conceitualmente o funcionamento de um ransomware.
- Compreender como um keylogger pode capturar entradas do usuário.
- Identificar riscos e possíveis sinais de comprometimento.
- Conhecer medidas de prevenção, detecção e resposta a incidentes.

## Escopo e segurança

Este repositório apresenta simulações didáticas e **não contém malware funcional**.

- **Ransomware:** o simulador apresenta, no terminal, etapas que um ransomware poderia realizar. Não criptografa, altera, renomeia ou exclui arquivos.
- **Keylogger:** o simulador recebe um texto digitado voluntariamente pelo usuário no terminal. Não monitora o teclado nem funciona em segundo plano.
- Não existem mecanismos de persistência, furtividade, evasão de antivírus, propagação ou comunicação com sistemas externos.

## Estrutura do projeto

```text
projeto-malwares-python/
├── README.md
├── docs/
│   └── relatorio_tecnico.md
├── ransomware/
│   └── simulador.py
├── keylogger/
│   └── simulador.py
└── results/
    └── resultados_demonstrativos.txt
```

## Tecnologias utilizadas

- Python 3
- Terminal
- Visual Studio Code / ambiente de desenvolvimento

## Como executar

É necessário ter o Python 3 instalado.

**1. Clonar o repositório:**

```bash
git clone URL_DO_SEU_REPOSITORIO
```

**2. Acessar a pasta do projeto:**

```bash
cd projeto-malwares-python
```

**3. Executar o simulador de ransomware:**

```bash
python ransomware/simulador.py
```

**4. Executar o simulador de keylogger:**

```bash
python keylogger/simulador.py
```

No simulador de keylogger, o texto é fornecido conscientemente pelo usuário e exibido apenas na sessão local, sem armazenamento ou transmissão.

## Documentação e resultados

O relatório técnico está disponível em:

`docs/relatorio_tecnico.md`

Os resultados demonstrativos podem ser consultados em:

`results/resultados_demonstrativos.txt`

## Conclusão

O estudo permitiu compreender os riscos que ransomware e keyloggers representam para a confidencialidade, integridade e disponibilidade das informações.

Também reforçou a importância de medidas preventivas, como atualizações de segurança, proteção de endpoints, backups testados, autenticação forte, princípio do menor privilégio e conscientização dos usuários.

---

**Autor:** PrivatIHugo

**Finalidade:** estudo e portfólio educacional.
