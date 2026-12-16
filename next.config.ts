import path from "node:path";
import type { NextConfig } from "next";

/**
 * next-intl finds the request config through the `next-intl/config` import, which its Next.js plugin
 * would alias for us. The plugin also loads native modules (@swc/core, @parcel/watcher) for its
 * message extractor, which we don't use and which fail on some CI builders (e.g. Cloudflare's
 * SWC cache-permission check), so the alias is declared here directly instead.
 */
const I18N_REQUEST_CONFIG = "./src/i18n/request.ts";

const nextConfig: NextConfig = {
  output: "standalone",
  images: { unoptimized: true },
  poweredByHeader: false,
  turbopack: {
    // Turbopack aliases must be relative paths
    resolveAlias: { "next-intl/config": I18N_REQUEST_CONFIG },
  },
  webpack(config) {
    config.resolve.alias = { ...config.resolve.alias, "next-intl/config": path.resolve(I18N_REQUEST_CONFIG) };
    return config;
  },
};

export default nextConfig;
