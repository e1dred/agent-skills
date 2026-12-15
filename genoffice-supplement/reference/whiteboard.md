# Whiteboard (`.whiteboard`, new in 0.14.835)

GenOffice's own skill and `genoffice guide whiteboard` list the ops. This holds only what running them showed
(CLI, 0.14.835, 2026-12-14). There is no render or convert for a board (`cannot render .whiteboard`), so check with
`whiteboard read --full` and, for style fields, the raw file: it is plain JSON.

## Traps
- **`group` does not move as one** from the CLI, though the guide says it does: moving one member left the other in
  place, and the group id is not a valid op target. Move all the ids yourself.
- **Deleting a connector's end object leaves a half-attached arrow** (`to` but no `from`). Only a flow that runs
  through the deleted object is rejoined. Read back after deletes.
- **`style` `stroke` does not colour a connector** (it is a box outline); use `update` `color` for a line.
- **Unknown fields are ignored without an error** (`add` with `foo`, `style` with `foo`); bad values are refused.
- **`shape:"text"` needs both `width` and `height`**; other shapes have defaults.
- `process`, `decision` and `connector` are stored as rectangle, diamond and ellipse, and `read` reports those.
- An `add` op's `id` is a name for that batch only; the lasting id is new (`read` it).
- `read` shows only `fontSize` of the style fields.
