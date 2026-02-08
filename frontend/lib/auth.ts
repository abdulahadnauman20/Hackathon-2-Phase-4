import { betterAuth } from "better-auth";
import { nextCookies } from "better-auth/next-js";
import { jwt } from "better-auth/plugins";
import { DatabaseSync } from "node:sqlite";
import path from "path";

export const auth = betterAuth({
  database: new DatabaseSync(path.join(process.cwd(), "auth.db")),
  secret: process.env.BETTER_AUTH_SECRET,
  baseURL: process.env.BETTER_AUTH_URL || "http://localhost:3000",
  emailAndPassword: {
    enabled: true,
  },
  plugins: [
    nextCookies(), // Required for Next.js to set cookies from auth responses
    jwt(), // JWT tokens for backend API authentication
  ],
});
