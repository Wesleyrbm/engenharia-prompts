# Revisão da implementação

Revise a implementação atual para cumprir integralmente a especificação da atividade.

## Requisitos

1. Cada aluno deve possuir exatamente 3 avaliações para que a situação final seja calculada.
2. Enquanto houver menos de 3 avaliações, a situação deve ser "Pendente".
3. A média deve ser ponderada, não aritmética simples.
4. Use os pesos:
   - Avaliação 1: peso 2
   - Avaliação 2: peso 3
   - Avaliação 3: peso 5
5. A situação final deve ser:
   - Aprovado: média >= 7.0
   - Exame: média >= 5.0 e < 7.0
   - Reprovado: média < 5.0
6. Continue impedindo mais de 3 notas.
7. Adicione testes para:
   - aluno sem notas;
   - aluno com menos de 3 notas;
   - aprovado;
   - exame;
   - reprovado;
   - tentativa de adicionar uma quarta nota;
   - cálculo correto da média ponderada.
8. Não altere desnecessariamente a estrutura atual do projeto.

## Critério de aceite

`pytest -q` deve passar sem falhas.
