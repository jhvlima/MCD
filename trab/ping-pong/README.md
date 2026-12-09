# Experimentos de tênis de mesa — MCD

Simulações e artigos do trabalho de tênis de mesa. Os notebooks 01–03 e os
notebooks de saques são do prof. Saulo Bortolon (publicados no Google
Classroom da disciplina); as entregas do grupo estão listadas abaixo. O
Classroom não define formato, prazo ou rubrica para essas atividades
(enunciados em [`../../materiais_classroom/ASSIGNMENTS.md`](../../materiais_classroom/ASSIGNMENTS.md)
e [`POSTS.md`](../../materiais_classroom/POSTS.md)).

## Entregas por atividade

| Atividade (Classroom) | Pedido do professor | Onde está |
| --- | --- | --- |
| 1 — *Primeiro Notebook: rebatendo a bola* (`quique_topspin`) | Estudar o notebook e os artigos, apontar erros/referências melhores e integrar com `competitive_robot_table_tennis` usando MuJoCo | [05_topspin_corrigido_mujoco.ipynb](05_topspin_corrigido_mujoco.ipynb): mapa de contato corrigido (casca esférica, Coulomb), comparação com v1/v2, resíduo de 1/3 do Craig, *screw-spin*, referências, 2 704 saques e 500 ralis da DeepMind simulados no MuJoCo e no modelo numpy, ajuste de coeficientes e golpe com bola do conjunto de dados; dados em [dados_deepmind/](dados_deepmind/README.md). Auditoria original abaixo |
| 2 — *Segundo Notebook: atingindo um alvo na mesa* (`quique_alvo`) | Raquete ~45°, subindo e avançando, escovando a bola; ~100 rad/s como alvo | [04_quique_alvo_45graus.ipynb](04_quique_alvo_45graus.ipynb): face a 40–50°, otimização com limites, alvo atingido a 40,4° com 473 rad/s; fronteira spin × erro mostra que 100 rad/s com face ~45° não passa a rede para esta bola de chegada |
| Último trabalho — saques artísticos (post de 03/12) e saque Craig (05/12) | Copiar e alterar o notebook de saques e informar quais saques foram replicados; gerar saques interessantes com o notebook Craig | [artigos/opcao_04_saques_artisticos/SAQUES_REPLICADOS.md](artigos/opcao_04_saques_artisticos/SAQUES_REPLICADOS.md) (lista e mensagem para o professor), artigo 4, `reproduzir_v45.py`, `secao11_comparacao_video.ipynb`, `reproduzir_saques_novos.py`, `verificar_fantasma_notebook6.py` e `saques_novos/` (fantasma corrigido em 08/12) |

## Artigos

Três versões preliminares sobre o piloto (27/10/2026) e o artigo 4, sobre
saques com backspin (03/12/2026, revisado em 07/12/2026), com LaTeX, PDF e
decisões/caminho próprios: [consultar os artigos](artigos/README.md).
Os enfoques são precisão e esforço de busca, aplicação de métodos numéricos
e verificação/consistência do simulador. As versões usam o piloto existente e
mantêm explícita a revisão pendente do contato.

## Pergunta de pesquisa proposta

**Como as tolerâncias de passagem pela rede e de pouso afetam a viabilidade
e o esforço computacional da busca de um golpe em um simulador com spin?**

Título provisório: *Busca de golpes de tênis de mesa com restrições de trajetória:
um estudo numérico de tolerâncias e parada antecipada*.

Hipótese a investigar: aceitar a primeira solução viável pode reduzir avaliações,
ao custo de menor precisão no alvo. Isso depende da tolerância, da semente e do
orçamento. O estudo é uma aplicação/análise didática; novidade científica não
foi demonstrada. Otimização de golpes e tolerância a erros já aparecem na literatura.

## O que existe no repositório

| Material | O que implementa | Papel no artigo |
| --- | --- | --- |
| [01_quique_topspin.ipynb](01_quique_topspin.ipynb) | Quaternions, RKMK, voo, impacto, referencial de Bishop e visualização | Fundamentação e verificações de atitude |
| [02_quique_alvo.ipynb](02_quique_alvo.ipynb) | Quique inicial; 5 parâmetros do golpe; DE e Nelder–Mead para pouso no alvo | Referência do problema de otimização |
| [03_quique_alvo_trajeto.ipynb](03_quique_alvo_trajeto.ipynb) | Repete o 02 e acrescenta 8 parâmetros, outro mapa de contato e portais de tolerância | Base do piloto de satisfatibilidade |

As trilhas de derivadas e otimização de `../../notebooks` ajudam na discussão de
integração e métodos numéricos. HMM e decomposições não são necessários para este
recorte. Os estados de bola da DeepMind (`competitive_robot_table_tennis`) são
usados no notebook 05; o modelo MuJoCo deles não é evidência experimental de
validação dos nossos notebooks.

## Auditoria antes de escrever conclusões

Os itens abaixo são verificações locais de código ou inferências explicitadas;
não representam validação experimental da bola/raquete.

1. **A comparação 02 versus 03 tem fatores misturados.** Além de mudar o número
   de parâmetros e o objetivo, `contact_forward_map_v2` aplica as matrizes a
   velocidades do ponto da bola, enquanto v1 usa velocidades do centro. Não é
   possível atribuir uma diferença apenas à parada antecipada. O piloto usa v2
   em ambos os braços da comparação.
2. **Há uma inconsistência de contato a investigar.** No teste com raquete parada,
   normal +z, entrada `(1,0,-1)` m/s e spin nulo, v1 retorna velocidade tangencial
   `0.4` m/s; v2 retorna `1.0` m/s. Ambos geram spin y de `30` rad/s. Em v2 surge
   momento angular sem mudança de momento linear tangencial, incompatível com um
   único impulso tangencial no contato da esfera. Isso sugere inadequação ao
   reutilizar as mesmas matrizes após mudar a variável de velocidade. Os números
   estão em `verificacoes.json`. Antes do experimento final, derivar um único mapa
   consistente com impulso, raio e momento de inércia; revisar também v1.
3. **S1/P1 não é uma restrição ativa.** O tempo de interceptação continua fixo;
   não se deve anunciar um algoritmo que otimiza três portais.
4. **Folga da bola:** o notebook mede altura do centro menos altura da rede.
   O piloto exige `z_centro - R_BALL - NET_HEIGHT >= NET_MARGIN` e cruzamento
   dentro da largura da rede. A margem de 4 cm é adicional ao raio de 2 cm.
5. **Pouso:** a detecção usa o plano infinito `z=R_BALL`, não a mesa finita.
   O avaliador exige pouso dentro do lado adversário da mesa.
6. **Limites:** o Nelder–Mead do 02 e da parte inicial do 03 não recebe `bounds`.
   A extensão v2 recebe limites. O piloto usa apenas DE com limites.
7. **Evento e passo:** o instante de quique é estimado por interpolação linear,
   seguido de reintegração; RK4 no voo não garante ordem quatro no pouso.
   Também se usa `searchsorted` para a rede, que pressupõe x monotônico.
8. **Atitude e spin:** no voo atual, spin é constante e as forças não dependem da
   atitude. RKMK não pode melhorar o pouso por essa via; sua avaliação deve usar
   erro angular. O teste de spin variável do piloto tem eixos não colineares e
   referência independente DOP853, sem executar o laço de milhões de passos do 01.
9. **Trajetória da raquete:** Hermite impõe velocidades lineares nas pontas;
   SLERP não impõe velocidades angulares arbitrárias. Substituir apenas o valor
   retornado nas pontas não torna a derivada da orientação compatível. Não há
   demonstração de alcançabilidade de um braço robótico.
10. **Calibração ausente:** arrasto, Magnus, restituição e acoplamentos são
    parâmetros do cenário, sem ajuste a medidas locais. O piloto preserva o
    modelo para auditar seu comportamento; seus resultados são condicionais a ele.
11. **Screw-spin e normal não são a mesma direção.** O mapa preserva a componente
    de spin na normal da raquete; isso não garante preservar a projeção na direção
    de voo, que ainda muda no impacto. A sugestão da seção 9 do 01 precisa dessa
    distinção na discussão do artigo.

## Executar o piloto

Na raiz do repositório, use o ambiente já documentado no README principal:

```bash
.venv/bin/python trab/ping-pong/experimentos.py \
  --saida trab/ping-pong/resultados/nova_execucao \
  --sementes 0 1 2 --maxiter 9 --popsize 5 --t2 0.10 --t3 0.12
```

A saída deve ser um diretório novo. Os notebooks, GIFs e figuras originais são
preservados. O script carrega células específicas do 03, cujos índices e hash
ficam no manifesto; após editar sua estrutura, revisar o carregamento.

- Comparação pareada: `primeira_viavel` versus `orcamento_completo`, com mesmo
  objetivo, limites, modelo e semente. A primeira interrompe por exceção; a segunda
  mantém DE até o orçamento, salvo convergência exata da população.
- População: `5 × 8 = 40`; até `(9+1) × 40 = 400` avaliações por busca.
  Não há refinamento local, para isolar a política de parada.
- Cenário de entrada e alvo são os do 03. Só as sementes de busca variam;
  isso não mede generalização para outras bolas de entrada.
- Tolerâncias em metros; `T2` no plano vertical da rede e `T3` no plano horizontal
  do pouso. Os centros dos portais permanecem fixos ao variar seus raios.
- Custo original preservado; aceitação mais estrita pela geometria da bola/mesa.
  A preferência por saída mais rápida permanece uma penalidade suave, não um
  requisito obrigatório. As velocidades são registradas.
- Busca com `dt=0.003` s; soluções congeladas reavaliadas em `0.0015`, `0.00075`,
  `0.0004` e `0.0002` s. A última é referência mais fina, não solução exata.
- Saídas: `manifesto.json` (hashes/ambiente/configuração), `execucoes.jsonl`
  (parâmetros, esforço, erros e sucesso), `convergencia.csv` e `verificacoes.json`.
- Cada chamada do objetivo simula duas vezes para obter custo e diagnósticos;
  os tempos incluem esse custo. Avaliações são chamadas do objetivo, não passos
  de integração. Não comparar esses tempos diretamente aos tempos dos notebooks.

As explorações de spin e punho do 01 têm um ensaio separado:

```bash
.venv/bin/python trab/ping-pong/experimentos_impacto.py \
  --saida trab/ping-pong/resultados/novos_impactos
```

São nove casos: base, backspin, sidespin, spin alinhado ao voo, spin alinhado à
normal, punho 0/14 rad/s e braço nulo com punho 0/14 rad/s. A velocidade de
entrada e a pose são fixadas no instante do impacto; não é uma reprodução de
chop completo nem da mudança de spin ao longo da chegada. O ensaio verifica
também a invariância do spin normal e o desaparecimento do efeito do punho com
braço nulo. O resultado fica em `impactos.json`, com parâmetros e hashes.

Para agregar três diretórios completos de busca e exportar CSV, PNG e PDF:

```bash
.venv/bin/python trab/ping-pong/resumir_experimentos.py \
  trab/ping-pong/resultados/piloto_2026-10-25_estreito \
  trab/ping-pong/resultados/piloto_2026-10-25 \
  trab/ping-pong/resultados/piloto_2026-10-25_amplo \
  --saida trab/ping-pong/resultados/resumo_2026-10-25
```

Os três pares variam os dois raios juntos. Para atribuir efeitos separadamente
a T2 e T3, uma etapa posterior deve cruzar os três valores de cada raio em uma
grade 3 × 3, mantendo os demais fatores fixos.

## Experimentos para o artigo

| ID | Pergunta | Desenho | Situação |
| --- | --- | --- | --- |
| E1 | O integrador de atitude converge? | Spin constante exato e variável não colinear; quatro passos; erro angular e norma | Executado pelo piloto |
| E2 | Qual o efeito da tolerância e da parada? | Pares `(T2,T3)` = `(0.05,0.06)`, `(0.10,0.12)`, `(0.15,0.18)` m; duas políticas; sementes 0, 1, 2 | Piloto; consultar resultados |
| E3 | O resultado é sensível à malha? | Mesmos parâmetros finais, cinco passos de integração | Executado para cada busca do piloto |
| E4 | Há ganho com mais graus de liberdade? | 5 versus 8 parâmetros com **mesmo mapa de contato corrigido**, custo e orçamento | Pendente de revisão física |
| E5 | O golpe tolera incerteza de entrada? | Congelar golpes; perturbar posição, velocidade e spin com ruído declarado; sem reotimizar cada perturbação | Extensão opcional, ainda não executada |

Para a versão final, corrigir/revisar o contato primeiro, congelar o modelo e
repetir E2 com pelo menos 20 sementes, orçamento definido antes de olhar os
resultados e alvos central e laterais. Os 20 ensaios são uma escolha prática,
não cálculo de poder estatístico. Reportar sucessos como `k/n`, intervalos de
Wilson, mediana e intervalo interquartil de avaliações/tempo, erros e margem.
Manter falhas no denominador. Se não houver solução, registrar esgotamento do
orçamento: isso não demonstra inviabilidade física.

Separar a análise de custo do objetivo da viabilidade geométrica. Mostrar também
o erro do pouso e a distância ao portal: a primeira solução viável não precisa
ser a mais precisa. Registrar casos em que a malha fina muda a classificação.

## Resultados observados em 25/10/2026

Foram concluídas **18 buscas**: três pares de tolerâncias, três sementes e duas
políticas. Todas satisfizeram o critério geométrico também em `dt=0.0002` s.
Isso corresponde a apenas 3/3 por condição, em uma única bola de entrada, com
o mapa v2 ainda sob revisão; não é taxa de sucesso de um robô ou de jogo real.

| T2/T3 (cm) | Avaliações: primeira viável / completa | Erro de pouso: primeira viável / completa (cm) |
| --- | --- | --- |
| 5/6 | 215 / 400 | 4.89 / 2.07 |
| 10/12 | 105 / 400 | 8.28 / 2.28 |
| 15/18 | 105 / 400 | 9.53 / 1.87 |

Valores são medianas de três sementes. A parada antecipada economizou avaliações
neste piloto, enquanto a busca completa aproximou mais o pouso do centro do
alvo. Não houve mudança da classificação de sucesso entre malhas; a maior
variação de distância ao portal, erro de pouso ou folga foi cerca de **0.030 mm**
em relação à malha mais fina. Essa estabilidade numérica não corrige o modelo físico.

O teste de atitude de E1 apresentou erros de aproximadamente `2.19e-6`,
`1.37e-7`, `8.53e-9` e `5.33e-10` rad, com passos de `0.1`, `0.05`, `0.025`
e `0.0125` s. As razões próximas de 16 são compatíveis com ordem quatro nesse
problema de referência. Para spin constante, a diferença para o exponencial
exato foi zero na precisão registrada.

Os nove impactos do 01 confirmaram as invariâncias implementadas: com braço
nulo, variar a velocidade angular do punho não alterou a saída; a componente de
spin normal à face foi preservada. A projeção na direção de voo mudou — por
exemplo, no caso alinhado ao voo, de `300` para cerca de `-303.61` rad/s.
Essa observação contradiz uma leitura geral de “screw-spin preservado”.

Artefatos para conferir os valores:

- [Tabela completa, com quartis e sucessos](resultados/resumo_2026-10-25/resumo.csv).
- [Figura PNG](resultados/resumo_2026-10-25/piloto.png) e [figura PDF](resultados/resumo_2026-10-25/piloto.pdf).
- [Sensibilidade de malha](resultados/resumo_2026-10-25/sensibilidade.json).
- [Erros de atitude e teste do contato](resultados/piloto_2026-10-25/verificacoes.json).
- [Nove impactos controlados](resultados/impactos_2026-10-25/impactos.json).

**Próxima etapa prioritária:** revisar o mapa de contato e repetir as buscas
antes de transformar esses números em resultados finais do artigo. Formato e
sintaxe dos três notebooks foram verificados; animações e execução integral
dos notebooks não fizeram parte desta rodada.

## Estrutura sugerida do artigo

1. **Introdução:** problema de devolução para alvo; pergunta e recorte simulado.
2. **Fundamentação:** quaternions, integração, forças, impacto e DE; fontes abaixo.
3. **Método:** equações/convenções, parâmetros/unidades, restrições, orçamento,
   sementes, política de parada e avaliação independente em malha fina.
4. **Resultados:** E1, tabela de E2 e análise de E3; citar artefatos e versões.
5. **Discussão:** precisão versus esforço, limitações do contato, cenário único,
   ausência de calibração e de alcançabilidade robótica.
6. **Conclusão:** responder à pergunta somente com os resultados finais revisados.

Revisar o texto e as regras de uso de IA com o professor antes da entrega.
Não escrever resumo com alegação de superioridade usando apenas este piloto.

## Fontes e alcance da evidência

Consulta em 25/10/2026. Não é revisão sistemática nem auditoria de todas as
referências dos notebooks. Os títulos/autores abaixo não atribuem autoria dos
notebooks ao grupo: os notebooks são do prof. Saulo Bortolon.

| Fonte primária | Evidência e status | Limite |
| --- | --- | --- |
| [Sveier, Sjøberg e Egeland (2019), DOI 10.2514/1.G004578](https://doi.org/10.2514/1.G004578), [registro institucional](https://nva.sikt.no/registration/0198cc50a89b-4554bb8f-e135-4f65-911e-4ac5c93b0ed3) | `source-claim`: formulação de integração RKMK para quaternions | Base teórica; não prova a implementação local. O endereço antigo do PDF institucional redirecionou; resultado indexado consultado |
| [Koç, Maeda e Peters (2018), texto dos autores](https://www.ias.informatik.tu-darmstadt.de/uploads/Publications/Online_optimal_trajectory_generation.pdf) | `verified`: o trabalho otimiza instante e trajetória e avalia em simulação e robô | Nosso código fixa o instante e não reproduz esse controle ótimo |
| [Nakashima et al. (2010), repositório institucional](https://nagoya.repo.nii.ac.jp/records/12580) | `source-claim`: modelos de quique com atrito/elasticidade e dados experimentais | Resumo indexado consultado; acesso direto retornou HTTP 429. Equações e coeficientes locais ainda não conferidos |
| [Wang et al., DOI 10.1177/02783649251396979](https://doi.org/10.1177/02783649251396979) | `source-claim`: o resumo do editor aborda geração de movimento com tolerância a erros; publicação online em 18/12/2025 | Resumo consultado; não reproduzido. Tolerância a erro perceptual não equivale aos nossos portais geométricos |

Próxima revisão: conferir convenções do mapa de contato com a fonte completa e
confirmar com o professor o escopo e o formato do artigo.
