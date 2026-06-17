module.exports = {
  run: [
    {
      when: "{{!exists('app')}}",
      method: "shell.run",
      params: {
        message: "git clone https://github.com/rlemson7/ideogrammar app"
      }
    },
    {
      method: "shell.run",
      params: {
        venv: "env",
        message: "python -m py_compile app/comfy_proxy.py launch.py"
      }
    },
  ]
}
