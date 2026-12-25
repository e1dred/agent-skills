# Whiteboard (`.board` from 0.15.549, `.whiteboard` before)

GenOffice's own skill and `genoffice guide whiteboard` list the ops. This holds only what running them showed
(CLI, 0.14.835, 2026-12-14; re-checked on 0.15.549, 2026-12-24). The CLI reads and writes `.board` and `.whiteboard`
alike. There is no convert for a board, so check with `whiteboard read --full` and, for style fields, the raw file: it
is plain JSON.

## Traps
- **`group` does not move as one** from the CLI, though the guide says it does: moving one member left the other in
  place, and the group id is not a valid op target. Move all the ids yourself.
- **Deleting a connector's end object leaves a half-attached arrow** (`to` but no `from`). Only a flow that runs
  through the deleted object is rejoined. Read back after deletes.
- **`style` on a connector refuses `fontSize` or `stroke`** (`this kind of object does not take the op`; `stroke` is a box outline), though `strokeWidth` works; use `update` `color` for a line's colour. `style` on a box writes `stroke`, `bold`, `roomy` and `fontSize` into the board JSON, but `read` shows only `fontSize`.
- **Unknown fields beside valid ones are ignored without an error** (`add` with `foo`, `style` with `fontSize` and `foo`); bad values are refused.
- **`shape:"text"` needs `text`** and defaults to 270x55 when `width` and `height` are omitted; other shapes have defaults too.
- `process`, `decision` and `connector` are stored as rectangle, diamond and ellipse, and `read` reports those.
- An `add` op's `id` is a name for that batch only; the lasting id is new (`read` it).
- `read` shows only `fontSize` of the style fields.
