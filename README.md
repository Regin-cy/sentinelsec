# 🛡️ SentinelSec

### Cybersecurity Analysis Assistant

**Análise • Prevenção • Proteção**

O SentinelSec é um assistente de cibersegurança desenvolvido para apoiar o aprendizado e a análise defensiva de vulnerabilidades em aplicações e configurações.

O projeto tem como objetivo identificar possíveis falhas, avaliar riscos, recomendar correções e orientar a validação das melhorias de segurança.

---

## 🎯 Objetivo

Desenvolver um assistente especializado em cibersegurança defensiva, capaz de auxiliar estudantes e desenvolvedores na compreensão de vulnerabilidades e na aplicação de boas práticas de segurança.

## ⚙️ Funcionalidades

- Análise de possíveis vulnerabilidades em códigos.
- Identificação de problemas relacionados à segurança de aplicações.
- Avaliação de impacto, probabilidade e severidade.
- Recomendações de correções defensivas.
- Revisão e validação de alterações.
- Explicações educativas sobre segurança da informação.

## 🔍 Metodologia

O SentinelSec utiliza cinco etapas durante uma análise:

1. **Contextualização:** entender o sistema e confirmar a autorização.
2. **Identificação:** localizar possíveis vulnerabilidades.
3. **Avaliação:** analisar os riscos e suas consequências.
4. **Correção:** recomendar melhorias de segurança.
5. **Validação:** verificar se as alterações resolveram o problema identificado.

## 🧪 Laboratório prático

Foi desenvolvido um ambiente local de testes em Python utilizando SQLite.

Durante os testes, foi identificada uma vulnerabilidade de Injeção SQL causada pela concatenação de dados recebidos na consulta.

### Correção aplicada

A consulta foi modificada para utilizar parâmetros SQL, evitando que os dados de entrada sejam interpretados como parte do comando.

Os testes básicos realizados demonstraram que:

- Credenciais fictícias corretas são aceitas.
- Credenciais incorretas são rejeitadas.
- A consulta utiliza parâmetros SQL.

## 📁 Estrutura do projeto

```text
SentinelSec/
├── agent/
│   ├── persona.md
│   └── knowledge/
│       └── security-basics.md
├── skills/
│   └── vulnerability-analysis/
│       ├── SKILL.md
│       └── README.md
├── lab/
│   └── app.py
├── docs/
├── AGENTS.md
├── CLAUDE.md
└── README.md
```

## 🛠️ Tecnologias utilizadas

- Python
- SQLite
- Markdown
- Hermes Agent
- DIO Agent como projeto-base

## 🔐 Segurança

O SentinelSec tem finalidade educativa e defensiva.

As análises devem ser realizadas somente em ambientes próprios ou com autorização explícita.

O projeto não substitui uma auditoria profissional de segurança.

## 🚀 Desenvolvimento futuro

- Implementar armazenamento seguro de senhas com hash.
- Melhorar o tratamento de erros.
- Ampliar a base de conhecimento.
- Adicionar novas categorias de vulnerabilidades.
- Desenvolver relatórios mais completos de análise.

## 👨‍💻 Autor

Projeto desenvolvido como iniciativa de aprendizado e especialização em cibersegurança.

**SentinelSec — Conhecimento para proteger.**

## 🙏 Créditos e Agradecimentos

O projeto **SentinelSec** foi desenvolvido a partir do **[DIO Agent](https://github.com/digitalinnovationone/dio-agent)**, projeto original disponibilizado pela Digital Innovation One (DIO).

A estrutura inicial e os recursos do projeto original serviram como base para o desenvolvimento do SentinelSec. A partir dessa base, foram realizadas personalizações, adaptações e implementações próprias, incluindo uma nova identidade, documentação, metodologia de análise de segurança e um laboratório prático em Python.

Agradeço à **DIO** pela disponibilização do projeto original e pela oportunidade de utilizar essa base como parte do meu processo de aprendizado e desenvolvimento em tecnologia e cibersegurança.

**Projeto original:** https://github.com/digitalinnovationone/dio-agent

**Projeto personalizado:** https://github.com/Regin-cy/SentinelSec
