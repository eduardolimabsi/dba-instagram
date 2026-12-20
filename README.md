# dba-instagram

Artes dos posts do Instagram @dbalternativa (Distribuidora Alternativa), uma pasta por semana.
As imagens são publicadas pelo Metricool a partir dos links públicos deste repositório.

## Padrão visual
- Base preta (#0D0D0D) e amarelo da fachada (#FFC400); vermelho do logo (#D8261C) só para preço.
- Logo `_assets/logo.png` sempre no topo à esquerda; foto real da loja em `_assets/`.
- Fotos da loja (Eduardo, dez/2026): `fachada.jpg` e `fachada-frente.jpg` (fachada), `camara-fria.jpg` (câmara fria com cerveja: sexta/esquenta),
  `geladeiras.jpg` (parede de geladeiras: bebidas variadas, churrasco, feriados), `estoque-refri.jpg` (estoque de refri: posts sem álcool, calor),
  `balcao-tabacaria.jpg` (balcão com destilados e tabacaria; funcionário na foto, autorizado em 15/12/2026).
  Segundo lote: `mercearia-doces.jpg` (Snickers, Mentos, copos térmicos: posts de mercearia/doce), `mercearia-balas.jpg` (Mentos, balas, Trident),
  `vitrine-chicletes.jpg` (chicletes e pirulitos), `vitrine-entrada.jpg` (vitrine da entrada com destilados e a moldura amarela: posts gerais),
  `balcao-destilados-atendente.jpg` (destilados com funcionário de frente; uso autorizado por ele em 15/12/2026 — bom para posts de atendimento/"tem gente aqui até 00h"; sempre com aviso legal por mostrar bebida).
  Fotos com produtos de tabaco em destaque (`vitrine-essencias.jpg`, `vitrine-narguile.jpg`): NÃO usar como imagem principal —
  a lei brasileira restringe propaganda de produtos de tabaco fora do ponto de venda e o Instagram proíbe promover a venda de tabaco.
  Vá alternando as fotos para não repetir.
- Modelos: `chamada` (tipográfico), `foto` (foto da loja no topo), `oferta` (produto + preço).
- Gerar: `python3 _template/render.py <pasta> <pasta>/semana.json`

## Calendário de datas
`calendario.json` lista feriados (nacionais e do DF), datas comerciais e locais (ex.: aniversário de Ceilândia) com o que fazer em cada uma.
Toda segunda a tarefa semanal verifica os próximos 14 dias e cria flyers extras. Preencha "horario" quando a loja abrir em horário diferente num feriado.

## Limite do Metricool (20 publicações/mês)
`publicacoes.json` registra cada post e story criado no Metricool, contando pelo mês da data de publicação.
Enquanto o mês tiver menos de 20, a tarefa de segunda agenda normalmente. A partir da 21ª, ou se o Metricool recusar por limite,
cada publicação vira uma tarefa avulsa que roda uns 5 minutos antes do horário e cria o post para dali a 2 minutos ("publicar na hora").
Se mesmo assim o Metricool recusar, o Eduardo recebe uma notificação com a arte e a legenda para postar à mão.

## Regras de fotos e legendas (pedido do Eduardo, 15/12/2026)
- Foto com bebida alcoólica ou produto de tabacaria aparecendo sai **embaçada** (lista `FOTOS_COM_ALCOOL` no `_template/render.py`; o script aplica sozinho). Fachadas e fotos de refri/mercearia ficam nítidas.
- Legendas nunca usam palavras que o Instagram restringe. Na prática:
  - nada de palavras de venda junto com álcool: venda, vende, vendemos, compre, comprar, preço, R$, promoção, oferta, desconto, barato, liquidação;
  - nada de incentivo a excesso: open bar, trincando, beber até cair, ressaca, "rodada", "sem limite";
  - nada de tabacaria: a palavra "tabacaria" e produtos (cigarro, tabaco, essência, narguilé, vape, pod, seda, isqueiro) não entram na legenda nem nos chips da arte;
  - hashtags sem nome de bebida alcoólica ou de venda (sem #cerveja, #bebidas, #drinks, #deliverydebebidas, #sextou); use só as locais: #ceilandia #ceilandiasul #brasiliadf #distribuidora #deliveryceilandia #churrasco #domingo #fimdesemana #natal;
  - aviso legal na legenda: "Beba com moderação. Proibido para menores de 18 anos." (sem a palavra "venda").
- Entrega: a loja NÃO tem entrega própria (motoboy). Entrega é só pelo iFood. Nunca escrever "a gente leva", "a gente entrega" ou "delivery pelo WhatsApp"; frisar "Entrega só pelo iFood". WhatsApp (61) 98341-7930 só como contato (pedido do Eduardo, 20/12/2026).
