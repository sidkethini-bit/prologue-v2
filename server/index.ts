import "./load-env";
import express, { type Request, Response, NextFunction } from "express";
import { registerRoutes } from "./routes";
import { serveStatic } from "./static";
import { createServer, type Server } from "http";

const app = express();
const httpServer = createServer(app);

declare module "http" {
  interface IncomingMessage {
    rawBody: unknown;
  }
}

app.use(
  express.json({
    verify: (req, _res, buf) => {
      req.rawBody = buf;
    },
  }),
);

app.use(express.urlencoded({ extended: false }));

export function log(message: string, source = "express") {
  const formattedTime = new Date().toLocaleTimeString("en-US", {
    hour: "numeric",
    minute: "2-digit",
    second: "2-digit",
    hour12: true,
  });

  console.log(`${formattedTime} [${source}] ${message}`);
}

app.use((req, res, next) => {
  const start = Date.now();
  const path = req.path;
  let capturedJsonResponse: Record<string, any> | undefined = undefined;

  const originalResJson = res.json;
  res.json = function (bodyJson, ...args) {
    capturedJsonResponse = bodyJson;
    return originalResJson.apply(res, [bodyJson, ...args]);
  };

  res.on("finish", () => {
    const duration = Date.now() - start;
    if (path.startsWith("/api")) {
      let logLine = `${req.method} ${path} ${res.statusCode} in ${duration}ms`;
      if (capturedJsonResponse) {
        logLine += ` :: ${JSON.stringify(capturedJsonResponse)}`;
      }

      log(logLine);
    }
  });

  next();
});

(async () => {
  await registerRoutes(httpServer, app);

  app.use((err: any, _req: Request, res: Response, next: NextFunction) => {
    const status = err.status || err.statusCode || 500;
    const message = err.message || "Internal Server Error";

    console.error("Internal Server Error:", err);

    if (res.headersSent) {
      return next(err);
    }

    return res.status(status).json({ message });
  });

  // importantly only setup vite in development and after
  // setting up all the other routes so the catch-all route
  // doesn't interfere with the other routes
  if (process.env.NODE_ENV === "production") {
    serveStatic(app);
  } else {
    const { setupVite } = await import("./vite");
    await setupVite(httpServer, app);
  }

  // ALWAYS serve the app on PORT (default 4444). In development, if PORT was not set
  // explicitly and the default is busy, try the next ports so a stray process does not block startup.
  const rawPort = process.env.PORT;
  const portExplicit = typeof rawPort === "string" && rawPort.length > 0;
  const preferredPort = Math.max(1, Math.min(65535, parseInt(rawPort || "4444", 10) || 4444));
  const host = process.env.HOST || "0.0.0.0";
  const portMax = portExplicit ? preferredPort : Math.min(65535, preferredPort + 25);

  const listenOnce = (server: Server, port: number, hostname: string) =>
    new Promise<void>((resolve, reject) => {
      const onError = (err: NodeJS.ErrnoException) => {
        server.off("listening", onListening);
        reject(err);
      };
      const onListening = () => {
        server.off("error", onError);
        resolve();
      };
      server.once("error", onError);
      server.once("listening", onListening);
      server.listen(port, hostname);
    });

  let port = preferredPort;
  for (;;) {
    try {
      await listenOnce(httpServer, port, host);
      break;
    } catch (err) {
      const e = err as NodeJS.ErrnoException;
      if (e.code === "EADDRINUSE" && !portExplicit && port < portMax) {
        log(`port ${port} in use, trying ${port + 1}…`, "express");
        port++;
        continue;
      }
      if (e.code === "EADDRINUSE") {
        console.error(
          `[express] Port ${port} is already in use. Stop the other listener or pick another port.\n` +
            `  List process:  lsof -nP -iTCP:${port} -sTCP:LISTEN\n` +
            `  Or run:        PORT=${Math.min(65535, port + 1)} npm run dev`,
        );
      } else {
        console.error("[express] listen failed:", err);
      }
      process.exit(1);
    }
  }
  if (port !== preferredPort) process.env.PORT = String(port);
  log(`serving on port ${port}`);
})();
