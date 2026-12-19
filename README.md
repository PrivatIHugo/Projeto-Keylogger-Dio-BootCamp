# Estudo de Ransomware e Keylogger com Python

Projeto educacional desenvolvido para o desafio da DIO. O objetivo é compreender, documentar e demonstrar de forma segura conceitos relacionados a ransomware e keylogger, além de estudar medidas de prevenção e defesa.

## Objetivos
- Entender, em nível conceitual, como funciona um ransomware.
- Compreender como um keylogger pode capturar entradas do usuário.
- Identificar riscos e sinais de comprometimento.
- Conhecer medidas de prevenção, detecção e resposta.

## Escopo e segurança
Este repositório é uma demonstração didática. **Não contém malware funcional**:
- O módulo de ransomware apenas apresenta, no terminal, as etapas que um ransomware poderia realizar. Não criptografa, altera, renomeia ou exclui arquivos.
- O módulo de keylogger recebe um texto digitado voluntariamente no próprio terminal. Não monitora teclado, não funciona em segundo plano e não envia informações por e-mail ou rede.
- Não há persistência, furtividade, evasão de antivírus, propagação ou acesso a sistemas externos.

## Estrutura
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

## Como consultar
Leia primeiro `docs/relatorio_tecnico.md`. Os scripts são opcionais e servem apenas para ilustrar conceitos sem modificar arquivos nem capturar teclas globalmente.

Para executar uma demonstração, com Python 3 instalado:
```bash
python ransomware/simulador.py
python keylogger/simulador.py
```

No simulador de keylogger, o texto é fornecido conscientemente pelo usuário e exibido apenas na sessão local. Nada é salvo ou transmitido.

## Conclusão
O estudo demonstra que ransomware e keyloggers ameaçam a confidencialidade, integridade e disponibilidade das informações. A prevenção depende de atualizações, proteção de endpoints, backups testados, autenticação forte, menor privilégio e conscientização dos usuários.

**Autor:** PrivatIHugo  
**Finalidade:** estudo e portfólio educacional.
