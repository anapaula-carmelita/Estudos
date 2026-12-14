# Princípio Aberto/Fechado (OCP) — Arquitetura Limpa em Python

Este diretório documenta o estudo prático do **Capítulo 8 (OCP — Open/Closed Principle)** do livro *Arquitetura Limpa* (Robert C. Martin), aplicado a um cenário realista de integração de sistemas orientado a eventos.

---

## 1. Contexto do Cenário: Consumidor de Barramento e Fluxo de Eventos

Na arquitetura de integração de sistemas (SOA / mensageria), o fluxo acontece em quatro etapas principais:

```text
[Sistema Produtor] ──► [Barramento / Broker] ──► [Consumer Adapter] ──► [EventPipeline (Use Case)] ──► [EventRepository]
```

1. **Origem da Informação (Sistema Produtor e Barramento):**
   * Um sistema externo (ex.: gateway de pagamento ou portal de login) publica um **evento bruto** com os dados mínimos de um fato ocorrido (ex.: `{"type": "payment", "amount": 2500.0}`).
   * O **barramento** (ESB ou *message broker*) faz o transporte e o roteamento da mensagem até a fila ou tópico que este serviço consome.
   * Na borda externa da Arquitetura Limpa, um adaptador de entrada (*Consumer / Listener*) lê a mensagem do barramento e a repassa como um dicionário Python para o núcleo da aplicação (`EventPipeline`), isolando a regra de negócio de protocolos de rede ou filas.

2. **Processamento e Regras de Enriquecimento (*Enrichment Rules*):**
   * Como o evento chega enxuto da origem, o consumidor intercepta a mensagem e acrescenta metadados e classificações de negócio antes da persistência (carimbo de data/hora, prioridade de auditoria, alertas de segurança ou etiquetas de compliance como LGPD).

3. **Destino da Informação Enriquecida (`EventRepository`):**
   * Após passar pelas regras, o evento completo é entregue à interface de saída `EventRepository`. Por ser uma abstração, o destino concreto pode variar sem alterar o caso de uso:
     * **Memória (`InMemoryEventStore`):** Usado nos testes automatizados (`unittest`) para validar o fluxo rapidamente sem dependências externas.
     * **Banco de Dados (Produção):** Um adaptador concreto pode persistir o evento enriquecido em bancos relacionais ou NoSQL para consulta e auditoria.
     * **Retorno ao Barramento:** Um adaptador de saída pode republicar o evento já classificado em um novo tópico para outros sistemas especialistas (como antifraude ou faturamento).

---

## 2. Comparação das Implementações

### `ocp_violation.py` — O Problema (Acoplamento Rígido)
* Toda a lógica de decisão fica concentrada dentro de uma única classe (`EventEnricherViolation`) usando blocos condicionais (`if / elif`).
* **Impacto:** Sempre que o negócio solicita uma nova regra de classificação (ex.: `payment`, `login`, `LGPD`), é obrigatório abrir e editar a classe principal já testada, aumentando o risco de regressão em regras existentes.

### `ocp_refactored.py` — A Solução (Arquitetura Limpa + OCP)
* O caso de uso (`EventPipeline`) e o orquestrador (`EventEnricher`) dependem apenas do contrato abstrato `EnrichmentRule`.
* **Direção da Dependência:** As regras específicas (`TimestampRule`, `HighValuePaymentRule`, `SuspiciousLoginRule`) dependem da abstração, e não o contrário.
* **Extensibilidade:** Novas regras (como `LgpdComplianceRule` nos testes) são criadas como classes independentes e injetadas na lista de regras, mantendo o núcleo **fechado para modificação** e **aberto para extensão**.

---

## 3. Nota Técnica: O Módulo `abc` do Python

Como o Python não possui palavras-chave nativas como `interface` ou `abstract`, utilizamos o módulo padrão **`abc` (*Abstract Base Classes*)** — conteúdo também abordado no currículo oficial da certificação **PCPP1 (*Python Advanced: Object-Oriented Programming*)**:

* **`ABC`:** Transforma a classe em um molde abstrato que não pode ser instanciado diretamente.
* **`@abstractmethod`:** Garante que toda subclasse implemente obrigatoriamente os métodos do contrato (`supports` e `apply`), levantando `TypeError` caso algum método seja omitido.

---

## 4. Como Executar os Testes

No terminal, dentro da pasta dos arquivos, execute a suíte de testes unitários:

```bash
python3 -m unittest -v test_ocp.py
```