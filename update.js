module.exports = {
  run: [
    {
      method: "shell.run",
      params: {
        message: "git pull"
      }
    },
    {
      method: "shell.run",
      params: {
        path: "app",
        message: "git pull --ff-only"
      }
    },
    {
      when: "{{exists('app/comfy_proxy.py')}}",
      method: "shell.run",
      params: {
        venv: "env",
        message: "python -m py_compile app/comfy_proxy.py launch.py"
      }
    }
  ]
}
