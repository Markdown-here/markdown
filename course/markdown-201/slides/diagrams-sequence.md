---
type: Slide
---

## Sequence diagrams

![bg right:52% 96%](../../../media/sequence-login.svg)

Who talks to whom, in order.

````markdown
```mermaid
sequenceDiagram
    Browser->>Server: Log in
    Server->>Database: Check password
    Database-->>Server: OK
    Server-->>Browser: Welcome
```
````

- `->>` is a call, `-->>` is a reply
- Each line is one arrow, top to bottom

<!--
The picture on the right is media/sequence-login.svg, drawn from media/sequence-login.mmd. Good for explaining an API, a login, or a hand-off between teams.
-->
