# Free model API allowances

Some clients in the catalog need a model provider. These documented free paths can help with light usage. API keys are still required, and the allowance belongs to the provider.

Official documentation reviewed on **12 December 2026**.

| Provider | Free path | Limit / example | Catch |
|---|---|---|---|
| [GroqCloud](https://console.groq.com/) | Free plan with model-specific request and token allowances. | The published free table lists gpt-oss-20b/120b at 30 RPM, 1,000 RPD, 8,000 TPM and 200,000 TPD; account limits can differ. | Every relevant limit applies at organization level. Supported model and tool features differ; inspect your account's Limits page. [Terms](https://console.groq.com/docs/rate-limits) |
| [OpenRouter :free models](https://openrouter.ai/models?max_price=0) | Use a currently available model ID ending in :free. | Published base allowance: 20 requests/minute and 50 requests/day for accounts below the 10-credit all-time purchase threshold. | The 1,000/day tier requires a qualifying credit purchase. Paid model IDs, tools, and routes can incur charges; model availability changes. [Terms](https://openrouter.ai/docs/api_reference/limits) |
| [Gemini Developer API](https://aistudio.google.com/api-keys) | Free input/output tokens for selected models in eligible accounts and regions. | There is no universal Gemini free quota: check the model's Free Tier column and your project's active rate limits. | Not every model is free. Free-tier content may be used to improve Google products; paid billing and tool charges are separate. [Terms](https://aistudio.google.com/docs/pricing) |
| [Cloudflare Workers AI](https://developers.cloudflare.com/workers-ai/) | 10,000 Neurons/day on Workers Free, resetting at 00:00 UTC. | The allocation is compute measured in Neurons, not 10,000 tokens or requests. | Some models require a paid billing method. Workers Paid bills eligible excess usage; select a model available on the free plan. [Terms](https://developers.cloudflare.com/workers-ai/platform/pricing/) |

## Do not count these as recurring free API credits

- **Hugging Face Inference Providers:** Current pricing lists no included monthly inference credits for free users; a credit purchase or subscription is required. Community Spaces are a different service. [Current source](https://huggingface.co/docs/inference-providers/en/pricing)
- **Cerebras promotional credit:** The documented $5 credit needs a valid payment method and expires after 30 days. It is not a recurring free allowance. [Current source](https://www.cerebras.ai/pricing)

## Connect a client

1. Read the client’s supported-provider guide. OpenAI-compatible does not guarantee every model feature.
2. Select a currently eligible free model. Disable paid fallbacks if your aim is zero API spend.
3. Make one small request, then inspect usage and remaining limits in the provider dashboard.
4. Choose a local model instead when it fits your hardware and quality requirements.

[Full collection](README.md)
