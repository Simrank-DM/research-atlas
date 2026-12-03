# Building a conceptual framework

1. List constructs from the question (independent, dependent, mediators, moderators, controls).
2. For each construct, find an established definition and validated measure (`statistical-analysis` measurement notes; specialization theory libraries).
3. For each path, record: theory that predicts it, prior empirical support (source IDs), expected sign, and boundary conditions.
4. Theoretical framework = one or two named theories that explain *why* the paths hold. Conceptual framework = your specific model.
5. Avoid: paths with no rationale; mixing levels (firm vs consumer) without saying so; a mediator that is just a re-measure of the outcome.

Mermaid pattern:

```mermaid
flowchart LR
  P[Perceived personalization] -->|H1 +| T[Trust]
  T -->|H2 +| PI[Purchase intention]
  PC[Privacy concern] -.->|H3 moderates| T
```
