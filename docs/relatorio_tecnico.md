# Relatório técnico — Estudo de Ransomware e Keylogger

## 1. Introdução
Ransomware e keyloggers são categorias de ameaças digitais que podem comprometer informações e a privacidade dos usuários. Este projeto apresenta seus conceitos, formas gerais de atuação, impactos e medidas defensivas, com demonstrações locais que não executam comportamentos maliciosos.

## 2. Ransomware

### 2.1 Conceito
Ransomware é um tipo de malware que impede ou dificulta o acesso a dados ou sistemas, frequentemente por meio de criptografia, e exige pagamento para supostamente restaurar o acesso.

### 2.2 Funcionamento em alto nível
Em um incidente típico, o código malicioso pode obter acesso ao ambiente, localizar dados acessíveis, afetar sua disponibilidade e apresentar uma mensagem de extorsão. O impacto pode incluir paralisação operacional, perda de dados, custos de recuperação e exposição de informações.

### 2.3 Demonstração segura
O arquivo `ransomware/simulador.py` apenas imprime uma sequência ilustrativa de eventos e uma mensagem fictícia. Ele não abre nem altera arquivos, não realiza criptografia e não implementa mecanismo de resgate.

## 3. Keylogger

### 3.1 Conceito
Keylogger é uma ferramenta ou malware que registra entradas de teclado. Quando usado de forma maliciosa, pode capturar informações sensíveis, como credenciais e mensagens.

### 3.2 Riscos
A captura indevida de teclas pode expor contas, dados pessoais, informações corporativas e conteúdo privado. A instalação pode ocorrer por anexos maliciosos, downloads não confiáveis ou comprometimento prévio do dispositivo.

### 3.3 Demonstração segura
O arquivo `keylogger/simulador.py` solicita que o próprio usuário digite uma frase de exemplo e a exibe no terminal. Não há captura global de teclas, execução oculta, gravação em arquivo ou envio por e-mail.

## 4. Medidas de prevenção e defesa
- **Atualizações:** manter sistema operacional, navegador e aplicativos atualizados.
- **Antivírus/EDR:** utilizar proteção confiável e manter as definições atualizadas.
- **Firewall:** restringir conexões desnecessárias e monitorar tráfego suspeito.
- **Backups:** manter cópias regulares, isoladas ou imutáveis, e testar a restauração.
- **Privilégio mínimo:** evitar o uso diário de contas administrativas.
- **Autenticação multifator:** habilitar MFA, especialmente em contas críticas.
- **Conscientização:** desconfiar de anexos, links e solicitações inesperadas.
- **Controle de aplicações:** instalar programas apenas de fontes confiáveis.
- **Resposta a incidentes:** diante de suspeita de infecção, isolar o equipamento da rede e acionar a equipe responsável; preservar evidências e seguir o plano de resposta.

## 5. Indicadores gerais de atenção
Comportamentos como arquivos que deixam de abrir, alterações inesperadas em nomes ou extensões, mensagens de extorsão, lentidão incomum, alertas de segurança e atividade inesperada de processos podem justificar investigação. Um sinal isolado não confirma infecção.

## 6. Limitações do projeto
As demonstrações são intencionalmente limitadas e não reproduzem a execução de malware real. Não foram realizados testes em redes, sistemas de terceiros ou serviços externos. Os resultados são demonstrativos, não evidências de um incidente real.

## 7. Conclusão
O estudo permitiu organizar os conceitos de ransomware e keylogger e relacioná-los aos princípios de confidencialidade, integridade e disponibilidade. A combinação de prevenção técnica, cópias de segurança, controle de acesso e conscientização reduz riscos e melhora a capacidade de resposta.

## 8. Referências para aprofundamento
- CISA — StopRansomware: https://www.cisa.gov/stopransomware
- NIST Cybersecurity Framework: https://www.nist.gov/cyberframework
- OWASP — Authentication Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html
