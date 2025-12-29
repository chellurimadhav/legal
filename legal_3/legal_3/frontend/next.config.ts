import type { NextConfig } from "next";
import path from "path";

const nextConfig: NextConfig = {
  // Set the workspace root to silence the warning about multiple lockfiles
  outputFileTracingRoot: path.join(__dirname, '../../'),
};

export default nextConfig;
