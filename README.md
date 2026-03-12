# Artificial_Intelligence_Fundamentals

1 - Descrição do Problema  

A empresa Sabor Express emfremta dificuldades na definição eficiente de rotas de entrega durante horários de pico. As rotas são definidas manualmente, causando:

 . Atrasos nas entregas
 . Maior consumo de combustível
 . Insatisfação dos clientes

O objetivo do projeto é desenvolver uma solução baseada em Inteligência Artificial para:

 . Encontrar o menor caminho entre os pontos de entrega
 . Agrupar entregas próximas
 . Minimizar tempo e distância percorrida

2 - Modelagem do Problema

A cidade foi modelada como um grafo ponderado:

 . Nós -> bairros ou locais de entrega
 . Arestas -> ruas
 . Peso -> tempo estimado ou distância

3.1 - Algoritmos Utilizados

 . A* (A-Star) Utilizado para encontrar o menor caminho entre dois pontos.
 Função de custo:
 f(n) = g(n) + h(n)
   Onde:
 . g(n) = custo real até o nó
 . h(n) = heurística (distância em linha reta)
  Justificativa:
 . Mais eficiente que BFS/DFS em grafos grandes
 . Usa heurística para acelerar a busca
 Referência prática: sostema Orion da UPS

3.2 - BFS ( Busca em Largura)

Utilizada para comparação de desempenho.
 . Garante menor caminho em grafos não ponderados
 . Mais lenta que A* em grafos grandes

3.3 - K-Means (clustering) 

Utilizado para agrupar entregas próximas.
Funcionamento:
1. Define K clusters
2. Calcula centróides
3. Agrupa pontos por proximidade
4. Atualiza centróides até convergir

Benefícios:
 . Reduz deslocamentos longos
 . Divide regiões entre entregadores

4 - Estratégia Final

 . Aplicar K-Means para agrupar entregas
 . Para cada grupo:
    . Calcular rota ideal usando A*
 . Comparar com abordagem manual

5 - Métricas de Avaliação

 . Distância total percorrida
 . Tempo médio por entrega
 . Número de nós explorados
 . Tempo de execução do algoritmo

6 - Resultados Esperados

 . Redução de 15–30% na distância total
 . Melhor distribuição de entregadores
 . Redução de custo operacional

7 - Limitações

 . Não considera tráfego em tempo real
 . Heurística pode não ser perfeita
 . Não resolve totalmente o problema do caixeiro viajante

8 - Trabalhos Futuros

 . Uso de aprendizado por reforço
 . Integração com dados reais de GPS
 . Uso de MILP para otimização global
 


