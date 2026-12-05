---
type: Slide
---

## Diagrams as code: flowcharts

![bg right:35% 80%](../../../media/flowchart-publish.svg)

[Mermaid](https://markdown.here/tools/mermaid/) turns a few lines of text into a diagram.

````markdown
```mermaid
flowchart TB
    Write --> Review
    Review --> Publish
```
````

- [GitHub](https://markdown.here/organizations/github/) draws this as a diagram
- Change a word, the diagram updates
- `TB` is Top-to-Bottom, `LR` is Left-to-Right

<!--
The picture on the right is media/flowchart-publish.svg, drawn from media/flowchart-publish.mmd. Marp doesn't draw Mermaid itself, which is a nice reminder that flavors differ. Switch to GitHub, or VS Code with a Mermaid extension, to show it drawn live.
-->
