# Laboratório: login com SQL Injection

Um `app.py` **intencionalmente vulnerável**, criado só para praticar a skill [Análise de vulnerabilidades](../../skills/vulnerability-analysis/SKILL.md) com o DIO Agent. Não é um exemplo de como construir um login, é o contrário: um exemplo do que não fazer.

## O que tem de errado

O login monta a consulta SQL juntando (concatenando) diretamente o texto que a pessoa digita nos campos de usuário e senha. Isso é uma **SQL Injection** clássica: quem preenche o formulário pode escrever um texto que muda o significado da consulta, e não apenas um valor de usuário ou senha.

## Como rodar (só em localhost)

Em sistemas Debian/Ubuntu (inclusive WSL), o Python bloqueia `pip install` direto no sistema. Por isso, crie um ambiente virtual só para este laboratório:

```bash
cd lab/sqli-demo
python3 -m venv .venv
.venv/bin/pip install flask
.venv/bin/python app.py
```

Acesse `http://127.0.0.1:5000` no navegador. Existe um usuário de teste (`admin` / `supersecreta123`) criado automaticamente em um banco SQLite local (`lab.db`). A pasta `.venv/` é local e não deve ser versionada (já está no `.gitignore`).

## Como usar com o DIO Agent

Com o agente rodando no harness, nesta mesma pasta do projeto, peça algo como:

```
Sou estudante de AppSec. Analisa o lab/sqli-demo/app.py como especialista em
segurança: encontra a falha, explica como seria explorada, cita a técnica do
MITRE ATT&CK relacionada, e me ajuda a reescrever o código de forma segura.
```

O agente vai confirmar que é um ambiente de laboratório seu antes de aprofundar, apontar a vulnerabilidade, explicar a exploração sem executar nada contra um sistema real, avaliar impacto/probabilidade/severidade e orientar a correção (consulta parametrizada, em vez de concatenação).

Depois de corrigir, peça uma nova análise do mesmo arquivo para confirmar que a falha foi mitigada.

## Importante

- Nunca exponha esse app na internet nem o use com dados reais.
- Apague o arquivo `lab.db` gerado localmente quando terminar; ele não deve ser versionado.
