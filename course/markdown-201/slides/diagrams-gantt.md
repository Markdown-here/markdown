---
type: Slide
---

## Gantt charts

![bg right:45% 92%](../../../media/gantt-launch.svg)

````markdown
```mermaid
gantt
    dateFormat YYYY-MM-DD
    Design   :d, 2026-03-02, 5d
    Develop  :v, after d, 10d
    Test     :t, after v, 4d
    Go live  :milestone, after t, 0d
```
````

- `after d` starts when task `d` ends
- Move one date and the rest follow

<!--
The picture on the right is media/gantt-launch.svg, drawn from media/gantt-launch.mmd. A project plan as text. The picture also sets axisFormat and tickInterval to keep the dates readable. Weekends count as working days unless you add an `excludes weekends` line.
-->
