#!/usr/bin/env python3
import argparse
import os
import signal
import socket
import subprocess
import sys
import threading
import time


def wait_for_port(host, port, proc, timeout=30.0):
  deadline = time.time() + timeout
  while time.time() < deadline:
    if proc.poll() is not None:
      return False
    try:
      with socket.create_connection((host, port), timeout=0.3):
        return True
    except OSError:
      time.sleep(0.2)
  return False


def stream_pipe(pipe, target):
  try:
    for line in iter(pipe.readline, ""):
      target.write(line)
      target.flush()
  finally:
    try:
      pipe.close()
    except OSError:
      pass


def main():
  parser = argparse.ArgumentParser(description="Launch Ideogrammar's ComfyUI proxy for Pinokio.")
  parser.add_argument("--host", default="127.0.0.1")
  parser.add_argument("--port", type=int, required=True)
  parser.add_argument("--comfy", default=os.environ.get("COMFY_URL", "http://localhost:8188"))
  parser.add_argument("--output-dir", default=os.environ.get("COMFY_OUTPUT_DIR", ""))
  args = parser.parse_args()

  root = os.path.dirname(os.path.abspath(__file__))
  app_dir = os.path.join(root, "app")
  proxy = os.path.join(app_dir, "comfy_proxy.py")
  if not os.path.isfile(proxy):
    print("Missing app/comfy_proxy.py. Run install.js first.", file=sys.stderr, flush=True)
    return 1

  cmd = [
    sys.executable,
    proxy,
    "--host", args.host,
    "--port", str(args.port),
    "--comfy", args.comfy,
  ]
  if args.output_dir:
    cmd.extend(["--output-dir", args.output_dir])

  proc = subprocess.Popen(
    cmd,
    cwd=app_dir,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True,
    bufsize=1,
  )

  def stop_child(_signum, _frame):
    if proc.poll() is None:
      proc.terminate()

  signal.signal(signal.SIGTERM, stop_child)
  signal.signal(signal.SIGINT, stop_child)

  if not wait_for_port(args.host, args.port, proc):
    print("Ideogrammar proxy did not become ready.", file=sys.stderr, flush=True)
    if proc.poll() is None:
      proc.terminate()
    return proc.wait()

  print(f"http://127.0.0.1:{args.port}", flush=True)

  threads = [
    threading.Thread(target=stream_pipe, args=(proc.stdout, sys.stdout), daemon=True),
    threading.Thread(target=stream_pipe, args=(proc.stderr, sys.stderr), daemon=True),
  ]
  for thread in threads:
    thread.start()

  return proc.wait()


if __name__ == "__main__":
  raise SystemExit(main())
