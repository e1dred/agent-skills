#!/usr/bin/env python3
"""Call the WordCraft live-MCP tools from the shell (no wordcraft-cli subprocess).

    WORDCRAFT_PORT=47822 IMGDIR=DIR python3 -I wcmcp.py '[["ui_inspect",{}],["get_text",{}]]'

Environment: WORDCRAFT_PORT (default 47822), WORDCRAFT_KEY_FILE (default: the app's
control-key file for that port), WORDCRAFT_HOST (only 127.0.0.1 is accepted),
LIM (characters of each text result to print, default 4000),
IMGDIR (folder where image results such as `screenshot` / `render_page` are saved as
img_N.png; default: the current folder).

The tools and their arguments are the ones in wordcraft_live_mcp.py; the app must be
running with `--control PORT`.
"""
import base64
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import wordcraft_live_mcp as live  # noqa: E402


def main(argv):
    if len(argv) < 2:
        sys.exit("usage: wcmcp.py '<json list of [tool, args]>'")
    try:
        calls = json.loads(argv[1])
    except ValueError as e:
        sys.exit("bad JSON call list: %s" % e)
    if not isinstance(calls, list):
        sys.exit("the call list must be a JSON array of [tool, args]")
    limit = int(os.environ.get("LIM", "4000"))
    img_dir = os.environ.get("IMGDIR", ".")
    image_number = [0]

    for item in calls:
        if not isinstance(item, list) or not item:
            print("[?] ERROR: each call must be [tool, args]")
            continue
        name = item[0]
        args = item[1] if len(item) > 1 else {}
        result = live.call_tool(name, args)
        parts = []
        for content in result.get("content", []):
            if content.get("type") == "image" and content.get("data"):
                image_number[0] += 1
                path = os.path.join(img_dir, "img_%d.png" % image_number[0])
                with open(path, "wb") as f:
                    f.write(base64.b64decode(content["data"]))
                parts.append("<image saved to %s>" % path)
            else:
                parts.append(content.get("text", "<%s>" % content.get("type")))
        text = "\n".join(parts)
        if result.get("isError"):
            text = "ERROR: " + (text or "tool failed")
        print("[%s] %s" % (name, text[:limit]))
    live.CLIENT.close()


if __name__ == "__main__":
    main(sys.argv)
