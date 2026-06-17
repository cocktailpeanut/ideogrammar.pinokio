module.exports = {
  run: [
    {
      when: "{{exists('app')}}",
      method: "fs.rm",
      params: {
        path: "app"
      }
    },
    {
      when: "{{exists('env')}}",
      method: "fs.rm",
      params: {
        path: "env"
      }
    }
  ]
}
