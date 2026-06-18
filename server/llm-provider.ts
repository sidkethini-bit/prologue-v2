import Anthropic, {
  APIConnectionError,
  APIConnectionTimeoutError,
} from "@anthropic-ai/sdk";
import OpenAI from "openai";

export type LlmProvider = "anthropic" | "openai";

export interface LlmMessage {
  role: "user" | "assistant";
  content: string;
}

export interface LlmResult {
  text: string;
  stopReason: string | null;
}

export interface LlmVisionImageBlock {
  base64: string;
  mediaType: "image/png" | "image/jpeg";
}

export interface LlmConfig {
  provider: LlmProvider;
  model: string;
  apiKey: string;
}

const DEFAULT_MODELS: Record<LlmProvider, string> = {
  anthropic: "claude-sonnet-4-20250514",
  openai: "gpt-5.4",
};

const VISION_MODELS: Record<LlmProvider, string> = {
  anthropic: "claude-sonnet-4-20250514",
  openai: "gpt-5.4",
};

export function resolveConfig(overrides?: { provider?: string; model?: string }): LlmConfig {
  const anthropicKey = process.env.ANTHROPIC_API_KEY?.trim();
  const openaiKey = process.env.OPENAI_API_KEY?.trim();

  let provider: LlmProvider;
  const envProvider = (overrides?.provider || process.env.PROLOGUE_LLM_PROVIDER || "").trim().toLowerCase();

  if (envProvider === "openai") {
    provider = "openai";
  } else if (envProvider === "anthropic") {
    provider = "anthropic";
  } else if (openaiKey && !anthropicKey) {
    provider = "openai";
  } else {
    provider = "anthropic";
  }

  const apiKey = provider === "openai" ? openaiKey : anthropicKey;
  if (!apiKey) {
    throw new Error(
      provider === "openai"
        ? "OPENAI_API_KEY is not set. Add it to .env (OPENAI_API_KEY=sk-...) or export it."
        : "ANTHROPIC_API_KEY is not set. Add it to .env (ANTHROPIC_API_KEY=sk-ant-...) or export it.",
    );
  }

  const model =
    overrides?.model?.trim() ||
    (provider === "openai"
      ? process.env.OPENAI_MODEL?.trim()
      : process.env.ANTHROPIC_MODEL?.trim()) ||
    DEFAULT_MODELS[provider];

  return { provider, model, apiKey };
}

export function resolveVisionConfig(overrides?: { provider?: string; model?: string }): LlmConfig {
  const base = resolveConfig(overrides);
  if (!overrides?.model) {
    const envModel =
      base.provider === "openai"
        ? process.env.OPENAI_MODEL?.trim()
        : process.env.ANTHROPIC_MODEL?.trim();
    base.model = envModel || VISION_MODELS[base.provider];
  }
  return base;
}

export async function llmChat(
  config: LlmConfig,
  params: { system?: string; messages: LlmMessage[]; maxTokens: number },
): Promise<LlmResult> {
  if (config.provider === "openai") {
    return openaiChat(config, params);
  }
  return anthropicChat(config, params);
}

export async function llmVision(
  config: LlmConfig,
  params: { system?: string; textPrompt: string; images: LlmVisionImageBlock[]; maxTokens: number },
): Promise<LlmResult> {
  if (config.provider === "openai") {
    return openaiVision(config, params);
  }
  return anthropicVision(config, params);
}

export function availableModels(): Array<{ provider: LlmProvider; model: string; label: string }> {
  const models: Array<{ provider: LlmProvider; model: string; label: string }> = [];

  if (process.env.ANTHROPIC_API_KEY?.trim()) {
    models.push(
      { provider: "anthropic", model: "claude-sonnet-4-20250514", label: "Claude Sonnet 4" },
      { provider: "anthropic", model: "claude-opus-4-6", label: "Claude Opus 4" },
      { provider: "anthropic", model: "claude-3-5-haiku-20241022", label: "Claude 3.5 Haiku" },
    );
  }

  if (process.env.OPENAI_API_KEY?.trim()) {
    models.push(
      { provider: "openai", model: "gpt-5.4", label: "GPT-5.4" },
      { provider: "openai", model: "gpt-5.4-mini", label: "GPT-5.4 Mini" },
      { provider: "openai", model: "gpt-5.4-nano", label: "GPT-5.4 Nano" },
      { provider: "openai", model: "o3", label: "o3" },
      { provider: "openai", model: "o4-mini", label: "o4-mini" },
      { provider: "openai", model: "gpt-4.1", label: "GPT-4.1" },
    );
  }

  return models;
}

// ── Anthropic implementation ────────────────────────────────────────────

async function anthropicChat(
  config: LlmConfig,
  params: { system?: string; messages: LlmMessage[]; maxTokens: number },
): Promise<LlmResult> {
  const client = new Anthropic({ apiKey: config.apiKey });
  const stream = client.messages.stream({
    model: config.model,
    max_tokens: params.maxTokens,
    system: params.system,
    messages: params.messages.map((m) => ({ role: m.role, content: m.content })),
  });
  const finalMessage = await stream.finalMessage();
  const text = finalMessage.content
    .filter((b) => b.type === "text")
    .map((b) => (b as { type: "text"; text: string }).text)
    .join("");
  return { text, stopReason: finalMessage.stop_reason };
}

async function anthropicVision(
  config: LlmConfig,
  params: { system?: string; textPrompt: string; images: LlmVisionImageBlock[]; maxTokens: number },
): Promise<LlmResult> {
  const client = new Anthropic({ apiKey: config.apiKey });

  type ContentBlock =
    | { type: "image"; source: { type: "base64"; media_type: string; data: string } }
    | { type: "text"; text: string };

  const contentBlocks: ContentBlock[] = [
    ...params.images.map(
      (img) =>
        ({
          type: "image" as const,
          source: { type: "base64" as const, media_type: img.mediaType, data: img.base64 },
        }),
    ),
    { type: "text" as const, text: params.textPrompt },
  ];

  const resp = await client.messages.create({
    model: config.model,
    max_tokens: params.maxTokens,
    system: params.system,
    messages: [{ role: "user", content: contentBlocks as Anthropic.MessageCreateParams["messages"][0]["content"] }],
  });

  const text = resp.content
    .filter((b) => b.type === "text")
    .map((b) => (b as { type: "text"; text: string }).text)
    .join("");
  return { text, stopReason: resp.stop_reason };
}

// ── OpenAI implementation ───────────────────────────────────────────────

async function openaiChat(
  config: LlmConfig,
  params: { system?: string; messages: LlmMessage[]; maxTokens: number },
): Promise<LlmResult> {
  const client = new OpenAI({ apiKey: config.apiKey });

  const messages: OpenAI.ChatCompletionMessageParam[] = [];
  if (params.system) {
    messages.push({ role: "system", content: params.system });
  }
  for (const m of params.messages) {
    messages.push({ role: m.role, content: m.content });
  }

  const resp = await client.chat.completions.create({
    model: config.model,
    messages,
    ...openaiTokenParam(config.model, params.maxTokens),
  });

  const choice = resp.choices[0];
  return {
    text: choice?.message?.content ?? "",
    stopReason: choice?.finish_reason ?? null,
  };
}

// Newer OpenAI models (o-series, gpt-5+) require `max_completion_tokens` and
// reject the legacy `max_tokens` parameter.
function openaiTokenParam(model: string, maxTokens: number): Record<string, number> {
  const needsCompletionTokens = /^o\d/.test(model) || /^gpt-5/.test(model);
  return needsCompletionTokens
    ? { max_completion_tokens: maxTokens }
    : { max_tokens: maxTokens };
}

async function openaiVision(
  config: LlmConfig,
  params: { system?: string; textPrompt: string; images: LlmVisionImageBlock[]; maxTokens: number },
): Promise<LlmResult> {
  const client = new OpenAI({ apiKey: config.apiKey });

  const imageContent: OpenAI.ChatCompletionContentPart[] = params.images.map((img) => ({
    type: "image_url" as const,
    image_url: { url: `data:${img.mediaType};base64,${img.base64}`, detail: "high" as const },
  }));

  const messages: OpenAI.ChatCompletionMessageParam[] = [];
  if (params.system) {
    messages.push({ role: "system", content: params.system });
  }
  messages.push({
    role: "user",
    content: [...imageContent, { type: "text" as const, text: params.textPrompt }],
  });

  const resp = await client.chat.completions.create({
    model: config.model,
    messages,
    ...openaiTokenParam(config.model, params.maxTokens),
  });

  const choice = resp.choices[0];
  return {
    text: choice?.message?.content ?? "",
    stopReason: choice?.finish_reason ?? null,
  };
}

export function describeLlmFailure(err: unknown): string {
  if (err instanceof APIConnectionTimeoutError) {
    return `${err.message} (client timed out waiting for api.anthropic.com)`;
  }
  if (err instanceof APIConnectionError) {
    const parts: string[] = [err.message.replace(/\.$/, "")];
    let c: unknown = (err as Error & { cause?: unknown }).cause;
    for (let depth = 0; c instanceof Error && depth < 6; depth++) {
      parts.push(c.message);
      c = (c as Error & { cause?: unknown }).cause;
    }
    const chain = parts.filter(Boolean).join(" → ");
    const tlsIssue = /issuer|UNABLE_TO_VERIFY|certificate verify|unable to get local|self signed|x509|ssl\/tls/i.test(
      chain,
    );
    if (tlsIssue) {
      return (
        `${chain}. ` +
        "Node is rejecting the HTTPS certificate (common with corporate SSL inspection). " +
        "Try: `npm run dev:with-system-ca` (Node 22.19+ uses the OS trust store / Keychain), " +
        "or before starting Node: `export NODE_EXTRA_CA_CERTS=/absolute/path/to/your-org-root.pem`. " +
        "Those variables must be set when the Node process starts, not mid-run."
      );
    }
    return (
      `${chain}. ` +
      "Check network/VPN/firewall, corporate proxy or SSL inspection, and that the API endpoint is reachable. " +
      "Optional: set ANTHROPIC_BASE_URL if your org routes the API through a gateway."
    );
  }
  if (err instanceof Error) return err.message;
  return String(err);
}
