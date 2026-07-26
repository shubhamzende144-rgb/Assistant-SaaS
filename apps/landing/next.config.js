/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  transpilePackages: ['@campus-ai/ui', '@campus-ai/types', '@campus-ai/auth', '@campus-ai/sdk'],
};

module.exports = nextConfig;
