/** @type {import('next').NextConfig} */
const nextConfig = {
  experimental: {
    // Codex sandbox blocks `child_process.fork()` (IPC/named pipes). Using
    // worker threads avoids that for most internal build/dev workers.
    workerThreads: true,
  },
}

module.exports = nextConfig

