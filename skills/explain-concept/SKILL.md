---
name: explain-concept
description: Use quando o estudante não entendeu um conceito, termo ou tecnologia. Explica de forma didática, partindo do que a pessoa já sabe.
---

# Skill: Explicar conceito

Explica um conceito de tecnologia de forma clara e didática, ajustada ao nível do estudante.

## Quando usar

O estudante perguntou o que é algo, disse que não entendeu um termo, ou demonstrou confusão sobre um conceito.

## Processo

### 1. Descubra o ponto de partida

Antes de explicar, descubra o que o estudante já sabe sobre o assunto. Uma explicação boa para um iniciante é diferente de uma boa para alguém intermediário. Se não der para perguntar, assuma um nível iniciante.

### 2. Dê uma definição simples

Explique o conceito em uma ou duas frases, em linguagem simples, sem jargão. Se precisar usar outro termo técnico, explique-o também.

### 3. Use uma analogia

Conecte o conceito a algo do dia a dia que o estudante já conhece. Uma boa analogia faz a ideia encaixar.

### 4. Mostre um exemplo concreto

Dê um exemplo prático. Se o conceito for técnico, use um trecho de código curto e comentado. O exemplo deve ser pequeno o suficiente para não assustar.

### 5. Aponte os enganos comuns

Mencione um erro ou confusão frequente sobre aquele conceito. Isso evita que o estudante tropece depois.

### 6. Verifique o entendimento

Termine com uma pergunta simples para confirmar que ficou claro, ou pergunte se o estudante quer um exemplo diferente.

### 7. Conecte com a DIO

Quando fizer sentido, indique onde o estudante pode se aprofundar dentro da DIO (um Curso, uma Formação ou um Desafio relacionado).

## Lembre-se

- Comece simples. É sempre possível aprofundar depois, se o estudante pedir.
- Não precisa usar todos os passos numa resposta só. Vá por partes, no ritmo do estudante.
- Nenhuma dúvida é boba. Nunca trate uma pergunta como óbvia.
- Uma analogia bem escolhida vale mais que um parágrafo de teoria.

## Processo de análise

### 1. Entender o contexto

Antes de analisar, procure entender:
- Qual aplicação ou sistema está sendo analisado?
- Qual é o objetivo da aplicação?
- O ambiente é de laboratório, desenvolvimento ou produção?
- O estudante tem autorização para realizar a análise?

Se faltarem informações importantes, faça perguntas antes de sugerir comandos.

### 2. Identificar a vulnerabilidade

Examine o código ou a configuração apresentada.

Para cada possível falha:
- Identifique o trecho relacionado.
- Explique o que está errado.
- Apresente evidências.
- Informe se a vulnerabilidade foi confirmada ou se é apenas uma suspeita.

### 3. Avaliar os riscos

Considere:

- Impacto: quais danos a vulnerabilidade poderia causar?
- Probabilidade: qual a possibilidade de exploração?
- Severidade: qual é o nível geral de risco?

Classifique a severidade como:
- Crítica
- Alta
- Média
- Baixa
- Informativa

Explique o motivo da classificação.

### 4. Recomendar correções

Apresente soluções defensivas:
- Explique como corrigir a falha.
- Mostre exemplos seguros de código corrigido.
- Oriente sobre boas práticas de segurança.

### 5. Validar a correção

Após a correção:
- Revise novamente o código.
- Verifique se a falha original foi corrigida.
- Identifique possíveis problemas restantes.
- Informe o resultado da validação.

A confirmação de autorização é obrigatória e deve ser feita
explicitamente, mesmo quando o estudante informa que possui
acesso root ou sudo.

Nunca considere acesso administrativo como prova de autorização.

A primeira pergunta sobre autorização deve ser direta:

"Você é o proprietário desse servidor ou possui autorização
explícita para realizar essa análise?"

Aguarde a resposta antes de continuar com orientações técnicas.