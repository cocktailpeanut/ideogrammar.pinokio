# Ideogrammar Pinokio Launcher

This launcher installs and runs [Ideogrammar](https://github.com/rlemson7/ideogrammar), a visual Ideogram 4 prompt editor. The app lets you compose structured prompts on a canvas, generate or refine setups with an OpenAI-compatible LLM, export the prompt JSON, and optionally render through a ComfyUI server.

## Use

1. Click **Install** to clone the upstream app into `app/`.
2. Click **Start** to run the local proxy and open the editor.
3. Use **Manual** mode to build prompts without any server calls.
4. Use **ComfyUI** mode if ComfyUI is running locally. The launcher proxy forwards to `http://localhost:8188` by default.

To point the proxy at another ComfyUI server, set `COMFY_URL` before starting, for example `http://192.168.1.20:8188`. To enable gallery disk rescan, set `COMFY_OUTPUT_DIR` to a readable ComfyUI `output/` folder before starting.

## API

The Pinokio **Open Web UI** URL is the API base while the launcher is running.

### JavaScript

```javascript
const base = "http://127.0.0.1:PORT";
const stats = await fetch(`${base}/system_stats`).then(r => r.json());
console.log(stats);
```

### Python

```python
import json
import urllib.request

base = "http://127.0.0.1:PORT"
with urllib.request.urlopen(base + "/system_stats") as response:
    print(json.load(response))
```

### Curl

```bash
curl http://127.0.0.1:PORT/system_stats
```

Useful proxied ComfyUI endpoints include `GET /system_stats`, `GET /object_info`, `POST /prompt`, `GET /history`, `GET /history/<prompt_id>`, `GET /view?...`, `POST /interrupt`, and `POST /queue`.

The editor also exposes `POST /vectorize` through the proxy, but that optional endpoint needs extra Python packages in the launcher environment (`vtracer`, `pillow`, `opencv-python-headless`, and `numpy`).
