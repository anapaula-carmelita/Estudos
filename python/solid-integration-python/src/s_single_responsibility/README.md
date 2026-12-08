# S — Single Responsibility Principle (SRP)

> *"Um módulo deve ter um, e apenas um, motivo para mudar."* — Robert C. Martin (*Arquitetura Limpa*)

Este módulo demonstra a aplicação do **Princípio da Responsabilidade Única (SRP)** no contexto de um **Roteador de Eventos de Integração**, comparando uma implementação acoplada com uma versão refatorada e testável.

---

## 1. Antes e Depois

### ❌ Violação (`violating.py`)
A classe `EventProcessor` concentra quatro responsabilidades distintas e com diferentes motivos para mudança:
1. **Validação e parsing** do payload JSON de entrada;
2. **Enriquecimento** do evento com metadados de roteamento;
3. **Persistência** do registro em armazenamento;
4. **Formatação e registro** da trilha de auditoria.

Qualquer alteração no formato do log, na estrutura do banco ou nas regras de validação exige editar a mesma classe, aumentando o risco de regressões.

### ✅ Refatoração (`refactored.py`)
Cada responsabilidade foi isolada em uma classe coesa, enquanto o orquestrador coordena apenas o fluxo de execução:

- **`EventValidator`**: valida o JSON e garante a presença dos campos obrigatórios (`event_id`, `type`).
- **`EventEnricher`**: aplica a regra de negócio de enriquecimento (`processed_at` e `source_bus`) sem mutar o dicionário original.
- **`InMemoryEventStore`**: encapsula a persistência dos eventos processados.
- **`AuditLogger`**: formata e registra as entradas de auditoria.
- **`EventPipeline` (`"UseCase"`)**: orquestra a execução sequencial das etapas sem conhecer detalhes internos de validação, armazenamento ou formatação — atuando também, estruturalmente, como uma **Facade** sobre esses componentes.

---

## 2. O Papel do Padrão Facade no SRP

Embora o **SRP** seja um princípio de design e o **Facade** (GoF) seja um padrão estrutural, os dois caminham juntos na solução clássica apresentada por Robert C. Martin em *Arquitetura Limpa*:

- **O efeito colateral da separação:** Ao dividir uma classe inchada em várias classes especialistas, ganha-se coesão e isolamento de mudanças, mas o código cliente precisaria conhecer, instanciar e chamar vários objetos na ordem correta.
- **A solução com Facade:** Para evitar que o chamador fique acoplado a todos esses colaboradores, cria-se uma fachada com pouquíssima lógica própria cuja única responsabilidade é delegar o fluxo para cada classe especialista.
- **Paralelo com o livro (`EmployeeFacade`):** No exemplo clássico do Uncle Bob, após separar `PayCalculator`, `HourReporter` e `EmployeeSaver` (cada um atendendo a um ator diferente), uma classe `EmployeeFacade` centraliza o acesso a eles. Neste módulo, o **`EventPipeline`** cumpre esse duplo papel: arquiteturalmente é o **Caso de Uso (`"UseCase"`)** e, estruturalmente, funciona como uma **Facade** para validação, enriquecimento, persistência e auditoria.

---

## 3. Diagrama de Dependências

Seguindo a representação clássica de casos de uso utilizada por Robert C. Martin, o orquestrador `EventPipeline` atua como o **Use Case** (e fachada de coordenação) que delega cada tarefa para componentes especializados:

![Diagrama SRP - EventPipeline UseCase](srp-diagram.jpg)

---

## 4. Mapeamento nas Camadas da Arquitetura Limpa

Analisando as classes deste exemplo sob a ótica das camadas da *Arquitetura Limpa*:

| Camada | Classe(s) | Papel no Fluxo |
| :--- | :--- | :--- |
| **Regras de Negócio da Aplicação (`UseCase`)** | `EventPipeline` | **Interactor / Use Case (e Facade)**: coordena o fluxo da aplicação de ponta a ponta sem implementar detalhes de infraestrutura. |
| **Domínio / Regras de Negócio** | `EventEnricher` | Executa a transformação de negócio (enriquecimento dos metadados do evento). |
| **Adaptadores de Interface (Entrada)** | `EventValidator` | Atua na borda de entrada, convertendo o JSON bruto e validando o contrato antes do processamento. |
| **Adaptadores de Interface (Base de Dados)** | `InMemoryEventStore` | **Gateway / Repositório**: abstrai a persistência dos dados (neste exemplo, em memória). |
| **Adaptadores de Interface (Saída / Infra)** | `AuditLogger` | Encapsula a formatação e o registro da trilha de auditoria. |
| **Controlador (*Controller*)** | *Não incluído* | Seria a camada externa (ex.: endpoint FastAPI, consumidor de fila ou CLI) que recebe a requisição e aciona `pipeline.run(...)`. |
| **Apresentação (*Presenter / View*)** | *Não incluído* | O caso de uso retorna apenas um `dict` puro; um *Presenter* converteria esse dado no formato exigido pelo cliente externo (HTTP status, XML, tela etc.). |

> **Nota:** As camadas de **Controller** e **Apresentação** foram intencionalmente omitidas neste módulo para manter o foco isolado na coesão interna do Caso de Uso e de seus colaboradores diretos.

---

## 5. Executando os Testes

Na pasta `solid-integration-python` do repositório, com o ambiente virtual ativado, execute:

```bash
python -m unittest discover -s tests -v
