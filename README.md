# Artificial_Intelligence_Fundamentals

1 - Descrição do Problema  

A empresa Sabor Express emfremta dificuldades na definição eficiente de rotas de entrega durante horários de pico. As rotas são definidas manualmente, causando:

 1. Atrasos nas entregas
 2. Maior consumo de combustível
 3. Insatisfação dos clientes

O objetivo do projeto é desenvolver uma solução baseada em Inteligência Artificial para:

 1. Encontrar o menor caminho entre os pontos de entrega
 2. Agrupar entregas próximas
 3. Minimizar tempo e distância percorrida

2 - Modelagem do Problema

A cidade foi modelada como um grafo ponderado:

 1. Nós -> bairros ou locais de entrega
 2. Arestas -> ruas
 3. Peso -> tempo estimado ou distância

3.1 - Algoritmos Utilizados

 1. A* (A-Star) Utilizado para encontrar o menor caminho entre dois pontos.
 Função de custo:
 f(n) = g(n) + h(n)
   Onde:
 2. g(n) = custo real até o nó
 3. h(n) = heurística (distância em linha reta)
  Justificativa:
 4. Mais eficiente que BFS/DFS em grafos grandes
 5. Usa heurística para acelerar a busca
 Referência prática: sostema Orion da UPS

3.2 - BFS ( Busca em Largura)

Utilizada para comparação de desempenho.
 1. Garante menor caminho em grafos não ponderados
 2. Mais lenta que A* em grafos grandes

3.3 - K-Means (clustering) 

Utilizado para agrupar entregas próximas.
Funcionamento:
1. Define K clusters
2. Calcula centróides
3. Agrupa pontos por proximidade
4. Atualiza centróides até convergir

Benefícios:
 1. Reduz deslocamentos longos
 2. Divide regiões entre entregadores

4 - Estratégia Final

 1. Aplicar K-Means para agrupar entregas
 2. Para cada grupo:
    3. Calcular rota ideal usando A*
 4. Comparar com abordagem manual

5 - Métricas de Avaliação

 1. Distância total percorrida
 2. Tempo médio por entrega
 3. Número de nós explorados
 4. Tempo de execução do algoritmo

6 - Resultados Esperados

 1. Redução de 15–30% na distância total
 2. Melhor distribuição de entregadores
 3. Redução de custo operacional

7 - Limitações

 1. Não considera tráfego em tempo real
 2. Heurística pode não ser perfeita
 3. Não resolve totalmente o problema do caixeiro viajante

8 - Trabalhos Futuros

 1. Uso de aprendizado por reforço
 2. Integração com dados reais de GPS
 3. Uso de MILP para otimização global
 


