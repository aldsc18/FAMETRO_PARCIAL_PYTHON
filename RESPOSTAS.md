# Respostas — Reflexão sobre os paradigmas

**Nome: André Luiz Drumond Sardinha Coutinho**
**Matrícula: 2536977**

## 1. Orientação a objetos
Quais foram as vantagens e as dificuldades de resolver o problema com classes (semanas 1 e 2)?

  - **Vantagens:** modelar o domínio com `Produto` (e subclasses) e `Carrinho` torna o código natural e legível. O polimorfismo permite que `imposto()` funcione de forma uniforme para qualquer produto, o encapsulamento com `@property` protege invariantes (como impedir preço negativo) e o `Carrinho` organiza o estado mutável e os erros esperados (`TypeError`, `ValueError`, `KeyError`) em um único lugar.

  - **Dificuldades:** exige mais estrutura inicial (classes, métodos especiais como `__len__` e `__contains__`, gestão de estado interno) e exige atenção para que operações que falham não deixem o objeto em estado inconsistente ou que alterações repetidas no mesmo item acumulem quantidades corretamente.


## 2. Programação funcional
Quais foram as vantagens e as dificuldades de resolver o problema com funções puras, sem classes e sem laços (semanas 3 e 4)?

  - **Vantagens:** funções puras e `Item` (`namedtuple`) imutável reduzem efeitos colaterais e facilitam prever e testar resultados. O uso de `map`, `filter`, `sorted` com `lambda`, *closures* (`criar_calculadora`) e composição (`compor`) deixa as transformações de dados declarativas e fáceis de combinar.

  - **Dificuldades:** trabalhar sem mutação e sem laços `for`/`while` exige acostumar-se a encadear expressões, compreensões e funções de ordem superior, além de garantir que cada etapa retorne novas estruturas e respeite o arredondamento (`round(..., 2)`) por unidade antes de multiplicar pela quantidade.


## 3. Comparação
Se o governo criasse uma nova categoria de produto (por exemplo, "redução de 30%"), o que você precisaria mudar em cada versão? Qual delas seria mais fácil de alterar? Por quê?

  - **O que mudar na versão OO:** criar uma nova subclasse de `Produto` (por exemplo, `ProdutoReduzido30`) sobrescrevendo `aliquota()` para retornar `0.70 * ALIQUOTA_PADRAO` (ou `round(0.70 * ALIQUOTA_PADRAO, 2)`), sem precisar alterar `Carrinho` nem os métodos `imposto()` e `preco_final()`.

  - **O que mudar na versão funcional:** adicionar a nova chave em `ALIQUOTAS` e atualizar a lógica de categorias em `criar_calculadora` (e em `gerar_relatorio`, se a nova categoria também devesse constar fixamente no relatório).

  - **Qual é mais fácil de alterar e por quê:** a versão funcional centraliza as alíquotas em `ALIQUOTAS`, então adicionar uma taxa no dicionário é imediato; já a versão OO é muito limpa para comportamentos específicos por tipo via nova subclasse sem mexer no carrinho, mas exige


## 4. Alíquota zero
Explique, com suas palavras, por que um produto da cesta básica ainda executa o método `imposto()` em vez de "pular" o cálculo.

  - Na Reforma Tributária (LC 214/2025), alíquota zero não é ausência de tributação nem isenção: o imposto existe no cálculo, mas sua taxa é `0%` (`preço × 0 = 0.0`), o que preserva os créditos das etapas anteriores da cadeia produtiva em vez de transformá-los em custo. No código, executar `imposto()` normalmente e obter `0.0` reflete esse mecanismo real e demonstra o polimorfismo na prática: todos os produtos respondem ao mesmo contrato de cálculo, cada um com sua alíquota.