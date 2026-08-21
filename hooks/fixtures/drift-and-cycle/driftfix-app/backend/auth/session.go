// Fixture de self-test (v1.151.0) — o ALVO da aresta `implements`.
//
// Este arquivo existe para provar tres coisas de uma vez:
//   1. `sources[].kind: code` produz `implements` (e nao `source`);
//   2. o alvo NAO e `.md`, logo nao entra no indice e cai em
//      `exists_unindexed` — a aresta e valida e NUNCA fica stale;
//   3. a fronteira do `ACTIVE_TRACK_RESOLUTION.md` §188 permanece: codigo e
//      ALVO de aresta, nunca node do grafo.
//
// Nao precisa compilar, nao precisa ser Go valido alem disto, e nao deve
// crescer: o que se mede aqui e a existencia do caminho, nao o conteudo.
package auth

func NewSession() {}
