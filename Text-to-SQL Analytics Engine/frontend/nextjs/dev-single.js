const { startServer } = require('next/dist/server/lib/start-server')

async function main() {
  const port = Number(process.env.PORT || 3001)
  const hostname = process.env.HOSTNAME || 'localhost'

  process.env.NODE_ENV = process.env.NODE_ENV || 'development'

  await startServer({
    dir: process.cwd(),
    port,
    allowRetry: false,
    isDev: true,
    hostname,
  })
}

main().catch((err) => {
  // eslint-disable-next-line no-console
  console.error(err)
  process.exit(1)
})

