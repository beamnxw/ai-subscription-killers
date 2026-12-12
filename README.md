![AI Subscription Killers — free alternatives to paid AI tools](assets/banner.png)

# AI Subscription Killers

**Find a free alternative before your next AI subscription renewal.**

<!-- stats:start -->
76 tools · 37 paid-product workflows · 13 categories · [JSON](data/catalog.json) / [CSV](data/catalog.csv)
<!-- stats:end -->

[Find your subscription](REPLACEMENTS.md) · [Ready starting routes](START-HERE.md) · [Free API allowances](FREE-APIS.md) · [Русский](README.ru.md)

Chat, coding, research, images, video, voice, writing, and automation. Each entry shows what the tool does, what you need to run it, and the catch.

> **LOCAL** uses your hardware. **SELF-HOST** needs your infrastructure. **BRING A MODEL** needs a compatible local backend or API. **FREE TIER** has service limits. A free app can still need a paid model. Matches cover specific workflows, with no promise of complete feature parity.

## Start with these

| What you want | Try | What you need to know |
|---|---|---|
| Everyday chat | [Duck.ai](https://duck.ai/) | Browser; daily limits, with advanced paid models kept separate. |
| Chat and search without running models | [Mistral Vibe](https://chat.mistral.ai/) | Free plan for simple tasks; account required. |
| Try Gemini models | [Google AI Studio](https://aistudio.google.com/) | Eligible models and regions; rate limits and data-use terms apply. |
| Make social graphics and images | [Microsoft Designer](https://designer.microsoft.com/) | Microsoft account; monthly AI credits. |
| Clean a voice recording | [Adobe Podcast](https://podcast.adobe.com/enhance) | Free audio allowance: 30 min/file, one hour/day. |
| Transcribe in a browser | [Whisper Web](https://huggingface.co/spaces/Xenova/whisper-web) | Model download; processing uses your device. |
| Chat with a local model | [LM Studio](https://lmstudio.ai/) | Download a model that fits your machine. |
| Ask questions about your documents | [AnythingLLM Desktop](https://anythingllm.com/desktop) | Select local chat and embedding models for a local route. |
| Code with your own model | [Cline](https://cline.bot/) | Connect a local backend or API; model access is separate. |
| Build an app from a prompt | [Dyad](https://www.dyad.sh/) | Desktop builder; connect a supported model provider. |
| Dictate into your apps | [Handy](https://handy.computer/) | Local models; OS permissions and hotkey setup may be needed. |
| Upscale an image | [Upscayl](https://upscayl.org/) | Desktop app; supported Vulkan-compatible GPU. |

[Starting routes and official setup links](START-HERE.md) · [Browse by the paid product you use](REPLACEMENTS.md)

## Browse the collection

<!-- navigation:start -->
[Chat assistants](#chat) · [Search & research](#research) · [Documents & knowledge](#documents) · [Writing & proofreading](#writing) · [Presentations](#presentations) · [Coding assistants](#coding) · [App & website builders](#app-builders) · [Automation & agents](#automation) · [Images & design](#images) · [Video & avatars](#video) · [Voice & audio](#voice) · [Transcription & dictation](#transcription) · [Music generation](#music)
<!-- navigation:end -->

<!-- catalog:start -->
<a name="chat"></a>

## Chat assistants

| Tool & task | Subscription workflow | Free path & setup | Practical limitation |
|---|---|---|---|
| [Chatbox](https://chatboxai.app/)<br>Keep conversations locally in a desktop client that connects to Ollama or your preferred commercial model provider. | ChatGPT Plus, Claude Pro | **LOCAL**<br>Desktop installer; a running Ollama server or an external provider account. | The open client does not include inference; Chatbox's bundled hosted AI service and provider API usage are separate. [Docs](https://github.com/chatboxai/chatbox) |
| [Cherry Studio](https://cherryai.com/)<br>Manage assistants, compare model responses, and consult local knowledge bases from one desktop AI workspace. | ChatGPT Plus, Claude Pro, NotebookLM | **LOCAL**<br>Desktop application; connect Ollama, LM Studio, or an external model provider. | Local storage does not make external providers private or free; OCR, search, and agent tools may require additional services. [Docs](https://github.com/CherryHQ/cherry-studio) |
| [DeepSeek App](https://download.deepseek.com/app/)<br>Use a hosted chat assistant with web search, reasoning, file uploads, and synchronized chat history. | ChatGPT Plus, Claude Pro | **FREE TIER**<br>Official mobile app and account | Free consumer app access does not include free DeepSeek API calls; service availability and usage controls apply. [Docs](https://download.deepseek.com/app/) |
| [Duck.ai](https://duck.ai/)<br>Chat with a selection of hosted models through DuckDuckGo without creating a separate AI account. | ChatGPT Plus, Claude Pro | **FREE TIER**<br>Browser; no model API key | Daily usage limits apply; advanced models and higher limits require a DuckDuckGo subscription. [Docs](https://duck.ai/) |
| [Google AI Studio](https://aistudio.google.com/)<br>Experiment with eligible Gemini models and prompts in Google's browser-based developer workspace. | ChatGPT Plus, Claude Pro | **FREE TIER**<br>Google account in an eligible region | Only selected models have free access, with rate limits; free-tier content may be used to improve Google products. [Docs](https://aistudio.google.com/) |
| [GPT4All](https://www.nomic.ai/gpt4all)<br>Use downloaded models for desktop conversations and ask questions across local document collections without a cloud account. | ChatGPT Plus, NotebookLM | **LOCAL**<br>Desktop application and downloaded model; configure LocalDocs folders for document questions. | Optimized for smaller consumer models; document answers depend on extracted text and do not reproduce NotebookLM audio overviews. [Docs](https://github.com/nomic-ai/gpt4all) |
| [Jan](https://jan.ai/)<br>Download models into a desktop assistant for private drafting, brainstorming, conversations, and reusable task-specific assistants. | ChatGPT Plus, Claude Pro | **LOCAL**<br>Windows, macOS, or Linux; download a model that fits available RAM or VRAM. | Local models use disk space and compute; small models may struggle with tasks handled by premium cloud assistants. [Docs](https://github.com/janhq/jan) |
| [LibreChat](https://www.librechat.ai/)<br>Combine conversations, projects, file context, and configurable agents across local or commercial models in one workspace. | ChatGPT Plus, Claude Pro | **SELF-HOST**<br>Self-host the Docker stack and configure local endpoints or provider credentials. | Model access, search services, and optional execution infrastructure are separate; commercial API calls remain billable. [Docs](https://www.librechat.ai/docs) |
| [LM Studio](https://lmstudio.ai/)<br>Find and run local models through a desktop chat interface, with document context and a compatible API server. | ChatGPT Plus, Claude Pro | **LOCAL**<br>Windows, macOS, or Linux; sufficient memory and storage for selected models. | The local application is free but proprietary; optional cloud inference and expanded hosted features have paid plans. [Docs](https://lmstudio.ai/docs/app) |
| [LobeHub](https://lobehub.com/)<br>Build a personal chat and agent workspace with configurable models, reusable assistants, and integrations for recurring work. | ChatGPT Plus, Claude Pro | **SELF-HOST**<br>Self-host the application; connect Ollama for local inference or configure a provider. | Formerly Lobe Chat; self-hosting does not include paid model access, and advanced agents need suitable models and integrations. [Docs](https://lobehub.com/docs/self-hosting/start) |
| [Mistral Vibe for work](https://mistral.ai/products/vibe/)<br>Use Mistral's hosted assistant for everyday questions, web searches, and short writing tasks. | ChatGPT Plus, Claude Pro, Jasper | **FREE TIER**<br>Mistral account and browser | Formerly Le Chat; the free plan covers simple tasks, while agents and long-running tasks require Pro. [Docs](https://mistral.ai/products/vibe/) |
| [Open WebUI](https://openwebui.com/)<br>Host a browser chat workspace for local models, reusable prompts, document questions, and optional connected tools. | ChatGPT Plus, Claude Pro | **SELF-HOST**<br>Docker or Python 3.12; Ollama or another compatible model endpoint. | The interface includes no hosted inference; local model quality and speed depend on hardware. Its license has branding conditions. [Docs](https://docs.openwebui.com/) |

<a name="research"></a>

## Search & research

| Tool & task | Subscription workflow | Free path & setup | Practical limitation |
|---|---|---|---|
| [GPT Researcher](https://gptr.dev/)<br>Turn a research question into a sourced report by collecting web evidence and synthesizing findings automatically. | ChatGPT Plus, Perplexity Pro | **SELF-HOST**<br>Python 3.12 or Docker; configure chat, embedding, and search providers. | Defaults use billable model and search APIs; Ollama and alternative retrievers need configuration, and research runs consume many calls. [Docs](https://docs.gptr.dev/) |
| [Khoj](https://khoj.dev/)<br>Ask questions across personal documents and the web, with reusable agents and scheduled research in a self-hosted assistant. | NotebookLM, Notion AI, Perplexity Pro | **SELF-HOST**<br>Docker or Python server; connect local or commercial models and add your sources. | The self-hosted route requires administration; optional web, image, and hosted model integrations may carry separate costs. [Docs](https://docs.khoj.dev/get-started/setup/) |
| [Local Deep Research](https://github.com/LearningCircuit/local-deep-research)<br>Investigate complex questions across web sources, academic papers, and private documents, then produce reports with citations. | ChatGPT Plus, Perplexity Pro | **SELF-HOST**<br>Docker Compose or Python; Ollama or a compatible endpoint and a configured search engine. | Deep research can be slow and memory-intensive locally; cloud models and some search integrations introduce usage charges. [Docs](https://github.com/LearningCircuit/local-deep-research) |
| [Vane (formerly Perplexica)](https://github.com/ItzCrazyKns/Vane)<br>Search the web, academic sources, or discussions and receive cited answers through a self-hosted research interface. | Perplexity Pro | **SELF-HOST**<br>Docker image includes SearXNG; add Ollama or another supported model provider. | A model backend is still required; search-engine availability and local model quality determine coverage and answer quality. [Docs](https://github.com/ItzCrazyKns/Vane) |

<a name="documents"></a>

## Documents & knowledge

| Tool & task | Subscription workflow | Free path & setup | Practical limitation |
|---|---|---|---|
| [AnythingLLM](https://anythingllm.com/)<br>Organize files into workspaces and chat with their contents using local models in an installable desktop application. | ChatGPT Plus, NotebookLM | **LOCAL**<br>Windows, macOS, or Linux desktop installer; download a local model or connect a provider. | Desktop is for one user; shared deployments need Docker, and local models still require sufficient memory and compute. [Docs](https://docs.anythingllm.com/installation-desktop/overview) |
| [kotaemon](https://github.com/Cinnamon/kotaemon)<br>Chat across document collections and inspect detailed citations with highlighted passages in an integrated PDF preview. | NotebookLM | **SELF-HOST**<br>Docker or the provided installation scripts; configure chat and embedding models, including local Ollama options. | Document parsing and indexing take resources; advanced multimodal or GraphRAG workflows add setup and may use paid APIs. [Docs](https://cinnamon.github.io/kotaemon/) |
| [Onyx Community Edition](https://www.onyx.app/)<br>Connect workplace knowledge sources, search their contents, and ask an assistant to answer using your team's indexed information. | ChatGPT Plus, NotebookLM, Notion AI | **SELF-HOST**<br>Self-host the service stack; configure connectors, an embedding model, and a chat model. | Community software and enterprise features use different licenses; model usage, infrastructure, and optional search services are separate. [Docs](https://github.com/onyx-dot-app/onyx) |
| [Open Notebook](https://www.open-notebook.ai/)<br>Collect sources into research notebooks, ask cited questions, transform notes, and generate configurable podcast-style audio discussions. | NotebookLM | **SELF-HOST**<br>Docker Compose; configure language and embedding models, plus speech providers for audio features. | Local Ollama covers chat and embeddings, not every speech feature; podcasts can require additional transcription and speech-generation services. [Docs](https://github.com/lfnovo/open-notebook#-quick-start) |
| [RAGFlow](https://ragflow.io/)<br>Parse complex documents into searchable datasets and build question-answering chats that link responses back to supporting passages. | NotebookLM, Notion AI | **SELF-HOST**<br>Docker Compose; recommended 4 CPU cores, 16 GB RAM, 50 GB disk, plus chat and embedding models. | This is a substantial server stack; local inference needs additional resources, and parsing quality varies with document layout. [Docs](https://ragflow.io/docs) |

<a name="writing"></a>

## Writing & proofreading

| Tool & task | Subscription workflow | Free path & setup | Practical limitation |
|---|---|---|---|
| [AppFlowy Local AI](https://appflowy.com/)<br>Write and organize notes, documents, and databases while using local AI to draft, revise, and discuss content. | Notion AI | **LOCAL**<br>AppFlowy Desktop and a local Ollama server with a compatible model. | The free path is local AI; hosted AI has trial or paid limits, and cloud collaboration has separate plan restrictions. [Docs](https://appflowy.com/guide/appflowy-local-ai-ollama) |
| [Harper](https://writewithharper.com/)<br>Catch English grammar and spelling issues locally in browsers, notes, and editors without sending prose to a server. | Grammarly | **LOCAL**<br>Install a supported browser extension, editor extension, or language-server integration. | English only; it is a local grammar checker and does not supply generative rewriting or marketing-copy workflows. [Docs](https://writewithharper.com/docs/integrations) |
| [LanguageTool](https://languagetool.org/)<br>Check spelling, grammar, and style across many languages using an open checker connected to supported writing applications. | Grammarly | **SELF-HOST**<br>Run the Java server or an office integration; point supported browser add-ons at the local server. | Self-hosted checks exclude cloud AI rules and synonyms; this replaces proofreading rather than Grammarly's complete generative-writing suite. [Docs](https://dev.languagetool.org/http-server) |
| [Writing Tools](https://github.com/theJayTea/WritingTools)<br>Select text in other applications and proofread, rewrite, summarize, change tone, or apply your own editing instructions. | Grammarly, Jasper | **LOCAL**<br>Windows, Linux, or macOS application; connect Ollama or an OpenAI-compatible provider. | Local use needs a separate model; hotkeys may conflict. It covers text editing, not Jasper's brand and campaign management. [Docs](https://github.com/theJayTea/WritingTools) |

<a name="presentations"></a>

## Presentations

| Tool & task | Subscription workflow | Free path & setup | Practical limitation |
|---|---|---|---|
| [Presenton](https://presenton.ai/)<br>Generate editable slide decks from prompts or documents, adjust layouts, and export PowerPoint or PDF presentations locally. | Beautiful.ai, Canva AI, Gamma | **LOCAL**<br>Desktop application or Docker; connect Ollama for local generation or bring provider API credentials. | Replaces presentation generation, not Canva's full design suite; image providers may charge separately and local model quality varies. [Docs](https://github.com/presenton/presenton) |

<a name="coding"></a>

## Coding assistants

| Tool & task | Subscription workflow | Free path & setup | Practical limitation |
|---|---|---|---|
| [Aider](https://aider.chat)<br>Terminal pair programmer that maps repositories, edits existing projects, commits changes, and runs configured linting or tests. | Claude Code, Cursor | **BRING A MODEL**<br>Python installation; Git project; supported cloud API or local model. | Model access is separate; local model quality and context capacity determine which repository tasks are practical. [Docs](https://aider.chat/docs/install.html) |
| [Antigravity CLI](https://antigravity.google/product/antigravity-cli/)<br>Google's terminal coding agent accepts natural-language development tasks and coordinates background subagents through a configurable interface. | Claude Code, Cursor, GitHub Copilot | **FREE TIER**<br>Supported computer and Google account; install the Antigravity CLI. | The proprietary individual tier has a weekly baseline quota and restricted model access; higher allowances require paid plans. [Docs](https://antigravity.google/download) |
| [Cline](https://cline.bot)<br>Agent for IDEs, desktop, and terminal that edits projects, runs commands, browses, and supports local model endpoints. | Claude Code, Cursor, GitHub Copilot | **BRING A MODEL**<br>Supported editor, desktop app, or CLI; model API key or local model server. | The client supplies no unlimited inference; hosted models incur provider charges and local models need suitable hardware. [Docs](https://docs.cline.bot/) |
| [goose](https://goose-docs.ai)<br>Desktop and terminal agent that performs coding tasks, connects MCP tools, and runs supported local models directly. | Claude Code | **LOCAL**<br>Desktop app or CLI; downloaded local model or external provider credentials. | Local inference consumes your hardware; connecting a hosted provider introduces its own usage costs. [Docs](https://goose-docs.ai/docs/quickstart) |
| [Kilo Code](https://kilo.ai)<br>Coding agent with planning, debugging, multi-file edits, terminal tools, and selectable cloud or Ollama models. | Claude Code, Cursor, GitHub Copilot | **BRING A MODEL**<br>VS Code, JetBrains, or CLI; provider access or running Ollama. | Gateway models are usage billed; effective local coding models can require substantial VRAM or unified memory. [Docs](https://kilo.ai/docs) |
| [OpenCode](https://opencode.ai)<br>Terminal and desktop coding agent with build and planning modes, provider choice, and automatic local model discovery. | Claude Code, Cursor | **LOCAL**<br>OpenCode app or CLI; Ollama, LM Studio, vLLM, or provider credentials. | The open client does not include paid provider usage; local models need enough memory and tool-calling capability. [Docs](https://opencode.ai/docs/) |
| [OpenHands Agent Canvas](https://openhands.dev)<br>Self-hosted control center that runs OpenHands or compatible coding agents and schedules engineering automations across backends. | Claude Code, Replit | **SELF-HOST**<br>Node.js 24+ and uv, or Docker; configured agent and model. | You operate the backend and fund model access; third-party agents may need separate subscriptions or API credentials. [Docs](https://docs.openhands.dev/openhands/usage/agent-canvas/first-time-setup) |
| [Pochi](https://github.com/TabbyML/pochi)<br>IDE coding agent that reads and edits projects, executes commands, and isolates concurrent tasks in Git worktrees. | Claude Code, Cursor, GitHub Copilot | **BRING A MODEL**<br>VS Code-compatible editor; supported provider API key or self-hosted model. | BYOK needs no Pochi account, but provider inference or self-hosted compute costs are yours. [Docs](https://docs.getpochi.com/) |
| [Qwen Code](https://github.com/QwenLM/qwen-code)<br>Coding agent with terminal and editor interfaces, MCP tools, skills, and support for multiple APIs or local models. | Claude Code, Cursor, GitHub Copilot | **BRING A MODEL**<br>Standalone app or Node.js 22+; API credentials or Ollama/vLLM endpoint. | Current Qwen-account sign-in requires Plus or Pro; BYOK usage costs and local hardware remain separate. [Docs](https://qwenlm.github.io/qwen-code-docs/en/users/configuration/auth/) |
| [Tabby](https://www.tabbyml.com)<br>Self-hosted coding assistant offering repository-aware completions and chat through editor extensions and an on-premises model server. | Cursor, GitHub Copilot | **SELF-HOST**<br>Tabby server, supported model and hardware, plus an editor extension. | You provide inference hardware and server maintenance; model size and GPU capacity constrain response quality and latency. [Docs](https://tabby.tabbyml.com/docs/getting-started) |
| [Zed](https://zed.dev)<br>Native code editor with an integrated agent and inline assistant that can use local or self-hosted model servers. | Cursor, GitHub Copilot | **LOCAL**<br>macOS, Linux, or Windows; local model server or provider credentials. | Local models need sufficient compute; Zed-hosted models and external agent subscriptions have separate billing. [Docs](https://zed.dev/docs/ai/use-a-local-model) |

<a name="app-builders"></a>

## App & website builders

| Tool & task | Subscription workflow | Free path & setup | Practical limitation |
|---|---|---|---|
| [bolt.diy](https://bolt.diy)<br>Browser development workspace that generates full-stack web apps with a code editor, terminal, live preview, and selectable models. | Bolt, Lovable, Replit, v0 | **SELF-HOST**<br>Desktop release or Node.js 22.12+ and pnpm; provider credentials or local endpoint. | Model usage and hosting are separate; WebContainers has enterprise commercial terms, and development now focuses on maintenance. [Docs](https://stackblitz-labs.github.io/bolt.diy/) |
| [Dyad](https://www.dyad.sh)<br>Local desktop app builder that generates applications on your computer using model API keys you control. | Bolt, Lovable, v0 | **BRING A MODEL**<br>macOS or Windows desktop; supported model API key. | The base app does not fund model usage; Pro code has a separate fair-source license. [Docs](https://www.dyad.sh/#download) |

<a name="automation"></a>

## Automation & agents

| Tool & task | Subscription workflow | Free path & setup | Practical limitation |
|---|---|---|---|
| [Activepieces Community Edition](https://www.activepieces.com)<br>No-code automation builder with app connectors, AI steps, branching, approvals, and extensible TypeScript integration pieces. | Make, Zapier | **SELF-HOST**<br>Docker Compose v2; PostgreSQL and Redis; at least 2 vCPU and 4 GB RAM. | You manage hosting and connected model costs; enterprise features use a commercial license. [Docs](https://www.activepieces.com/docs/install/overview) |
| [Dify](https://dify.ai)<br>Visual LLM application platform combining workflows, retrieval pipelines, agents, model management, and APIs for integrating generated applications. | Make, Zapier | **SELF-HOST**<br>Docker Compose; at least 2 CPU cores and 4 GiB RAM; model endpoint. | Focuses on AI applications; model and infrastructure costs remain, with additional license conditions for multi-tenant services and branding. [Docs](https://docs.dify.ai/getting-started/install-self-hosted) |
| [Kestra](https://kestra.io)<br>Workflow orchestrator with visual and YAML editing, schedules, event triggers, AI agent tasks, and model-agnostic integrations. | Make, Zapier | **SELF-HOST**<br>Docker or another supported host; storage, service credentials, and model endpoint. | Production operations and model usage are yours; enterprise governance capabilities require a paid edition. [Docs](https://kestra.io/docs/quickstart) |
| [Langflow](https://www.langflow.org)<br>Visual agent and workflow builder with a testing playground, customizable Python components, and API or MCP deployment. | Make, Zapier | **LOCAL**<br>Desktop app or Python 3.11–3.14 with uv; model and tool credentials. | Workflow execution still needs model access and suitable compute; it specializes in AI flows rather than every business integration. [Docs](https://www.langflow.org/desktop) |
| [n8n Community Edition](https://n8n.io)<br>Visual workflow platform combining app integrations, code steps, AI models, and multi-step agents on your own server. | Make, Zapier | **SELF-HOST**<br>Docker host; service credentials and model provider or local model endpoint. | Community Edition is free to self-host but source-available; infrastructure, model calls, and some team features cost extra. [Docs](https://docs.n8n.io/deploy/host-n8n/community-edition-features.md) |
| [Sim](https://sim.ai)<br>Workflow workspace for building visual AI agents, connecting business tools, managing knowledge, and scheduling monitored automation runs. | Make, Zapier | **SELF-HOST**<br>Node.js 20+ and Docker; PostgreSQL stack; model API key or local model. | Self-hosting requires operating the stack and funding models; enterprise governance features have separate plan terms. [Docs](https://docs.sim.ai/platform/self-hosting) |
| [Windmill](https://www.windmill.dev)<br>Code-first platform that turns scripts into scheduled workflows, APIs, interfaces, and AI agents using shared workers. | Make, Zapier | **SELF-HOST**<br>Docker Compose or Kubernetes; PostgreSQL; worker compute and model credentials. | You operate servers and pay model costs; packaged Community use has quotas and commercial-service restrictions. [Docs](https://www.windmill.dev/docs/advanced/self_host) |

<a name="images"></a>

## Images & design

| Tool & task | Subscription workflow | Free path & setup | Practical limitation |
|---|---|---|---|
| [ComfyUI](https://www.comfy.org/)<br>Build reusable node workflows for local image generation, editing, and model experimentation with extensive community integrations. | Adobe Firefly, Leonardo AI, Midjourney | **LOCAL**<br>Windows, Linux, or macOS; download compatible models; GPU strongly preferred. | Free local inference uses your hardware; cloud hosting and partner API nodes can cost money, and each model has separate terms. [Docs](https://github.com/Comfy-Org/ComfyUI) |
| [Draw Things](https://drawthings.ai/)<br>Generate and edit images offline on Apple devices using downloaded models, an expandable canvas, and local LoRA training. | Adobe Firefly, Leonardo AI, Midjourney | **LOCAL**<br>A supported iPhone, iPad, or Mac with enough storage and memory for selected models. | The free edition uses device compute; optional subscriptions exist, and model compatibility, performance, and licensing vary. [Docs](https://drawthings.ai/) |
| [InvokeAI](https://github.com/invoke-ai/InvokeAI)<br>Generate and edit images on a layered canvas with masking, regional prompts, asset boards, and reusable node workflows. | Adobe Firefly, Leonardo AI, Midjourney | **LOCAL**<br>Windows, Linux, or macOS; supported GPU; VRAM depends on the chosen model. | The community application runs locally for free; hosted providers bill your account, and downloaded models carry their own licenses. [Docs](https://github.com/invoke-ai/InvokeAI) |
| [Krita AI Diffusion](https://github.com/Acly/krita-ai-diffusion)<br>Paint with generative fill, outpainting, live previews, control layers, and upscaling directly inside the free Krita drawing application. | Adobe Firefly, Leonardo AI | **LOCAL**<br>Krita 5.2+ and a local ComfyUI backend; 6 GB NVIDIA VRAM recommended. | The local route requires model downloads and suitable hardware; the optional managed cloud service has separate pricing. [Docs](https://github.com/Acly/krita-ai-diffusion#getting-started) |
| [Microsoft Designer](https://designer.microsoft.com/)<br>Generate images and social graphics, remove backgrounds, and make visual edits in a browser. | Adobe Firefly, Canva AI, Midjourney | **FREE TIER**<br>Microsoft account | Free AI creation uses monthly credits; this is a limited hosted plan, with separate Microsoft usage terms. [Docs](https://designer.microsoft.com/) |
| [Upscayl](https://upscayl.org/)<br>Upscale low-resolution images in a desktop application for Windows, macOS, and Linux. | Topaz Gigapixel | **LOCAL**<br>Desktop app; supported Vulkan-compatible GPU | This is image upscaling, not text-to-image generation; incompatible GPUs and drivers can prevent processing. Upscayl Cloud is separate. [Docs](https://github.com/upscayl/upscayl#readme) |

<a name="video"></a>

## Video & avatars

| Tool & task | Subscription workflow | Free path & setup | Practical limitation |
|---|---|---|---|
| [CogVideoX](https://github.com/zai-org/CogVideo)<br>Experiment with local text-to-video and image-to-video generation through official command-line demos, Diffusers integration, and quantized inference options. | Kling, Runway | **LOCAL**<br>Python/PyTorch and compatible GPU; memory needs vary substantially by checkpoint and offloading settings. | The 2B model is Apache-2.0, while 5B models use a separate CogVideoX license; reduced-memory inference trades speed for accessibility. [Docs](https://github.com/zai-org/CogVideo#quick-start) |
| [FramePack](https://github.com/lllyasviel/FramePack)<br>Animate reference images through a local desktop interface that generates video progressively while limiting graphics-memory requirements. | Kling, Runway | **LOCAL**<br>Windows or Linux; supported NVIDIA RTX 30/40/50-series GPU with at least 6 GB VRAM. | Low VRAM does not mean fast rendering; laptop GPUs can take substantial time, and underlying model terms still apply. [Docs](https://github.com/lllyasviel/FramePack#installation) |
| [HunyuanVideo 1.5](https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5)<br>Generate videos from text and images with downloadable Tencent models, including accelerated configurations for compatible consumer graphics cards. | Kling, Runway | **LOCAL**<br>Linux, Python 3.10+, NVIDIA CUDA GPU; official minimum is 14 GB VRAM with offloading. | The Tencent Community License excludes the EU, UK, and South Korea; review territorial and other terms before downloading or deployment. [Docs](https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5) |
| [LivePortrait](https://github.com/KlingAIResearch/LivePortrait)<br>Transfer motion from a driving video to a portrait image with local inference and facial retargeting controls. | HeyGen, Synthesia | **LOCAL**<br>Python, FFmpeg, pretrained models, and CUDA GPU or Apple Silicon; manual environment setup. | This handles portrait animation, not a presenter studio; bundled InsightFace detection models require replacement for commercial use. [Docs](https://github.com/KlingAIResearch/LivePortrait) |
| [LTX-2.5](https://github.com/Lightricks/LTX-2)<br>Generate synchronized audio and video from prompts using local inference pipelines, downloadable weights, and optional quantization or offloading. | Kling, Runway | **LOCAL**<br>Python environment and capable GPU; default quick-start models total about 66 GiB of downloads. | Weights use the LTX-2.x Community License, separate from Apache code; entities with at least $10M annual revenue face paid-license requirements. [Docs](https://github.com/Lightricks/LTX-2) |
| [MuseTalk](https://github.com/TMElyralab/MuseTalk)<br>Synchronize a face video's lip movements to supplied speech audio using a locally run talking-avatar inference pipeline. | HeyGen, Synthesia | **LOCAL**<br>Python/PyTorch, CUDA setup, FFmpeg, and several downloaded model components. | Requires source face video and speech; dependency licenses apply, and the project flags HDTF dataset commercialization questions. [Docs](https://github.com/TMElyralab/MuseTalk#getting-started) |
| [Wan 2.2](https://github.com/Wan-Video/Wan2.2)<br>Create videos from text or reference images with downloadable models and workflows for local or self-managed GPU execution. | Kling, Runway | **LOCAL**<br>Python/PyTorch and NVIDIA GPU; official TI2V-5B example requires 24 GB VRAM with offloading. | Free weights do not include compute; official A14B examples need 80 GB VRAM, while optimized integrations have different requirements. [Docs](https://github.com/Wan-Video/Wan2.2#run-wan22) |

<a name="voice"></a>

## Voice & audio

| Tool & task | Subscription workflow | Free path & setup | Practical limitation |
|---|---|---|---|
| [Adobe Podcast Enhance Speech](https://podcast.adobe.com/enhance)<br>Upload a spoken-audio recording and download a version with reduced noise and improved speech clarity. | Descript, ElevenLabs Voice Isolator | **FREE TIER**<br>Adobe account and browser | Free: audio only, one file at a time, 30 minutes/file, 500 MB/file, and one hour/day; no strength adjustment. [Docs](https://podcast.adobe.com/enhance) |
| [CosyVoice](https://github.com/QwenAudio/CosyVoice)<br>Generate multilingual speech with reference-voice cloning, pronunciation controls, and streaming options through downloadable models and a local web interface. | ElevenLabs, Murf | **LOCAL**<br>Python environment, model and text-frontend downloads; GPU recommended for practical inference or serving. | A developer-oriented stack with multiple dependencies; optimized serving backends have additional hardware and version requirements. [Docs](https://github.com/QwenAudio/CosyVoice#install) |
| [F5-TTS](https://github.com/SWivid/F5-TTS)<br>Synthesize speech conditioned on reference audio using a local interface, with tools for voice experimentation and fine-tuning. | ElevenLabs, Murf | **LOCAL**<br>Python 3.10+, PyTorch for your device, FFmpeg, model weights, and reference speech. | Official pretrained models use a non-commercial CC-BY-NC license despite the MIT code; local generation still consumes your compute. [Docs](https://github.com/SWivid/F5-TTS#installation) |
| [Kokoro](https://huggingface.co/hexgrad/Kokoro-82M)<br>Turn text into natural speech with a compact downloadable model, multiple preset voices, and a lightweight Python inference library. | ElevenLabs, Murf, Speechify | **LOCAL**<br>Python, Kokoro package, model downloads, and language-specific phonemization dependencies such as espeak-ng. | Provides a speech engine rather than a reading app or voiceover studio; language and preset-voice coverage are finite. [Docs](https://github.com/hexgrad/kokoro#usage) |
| [OpenVoice](https://github.com/myshell-ai/OpenVoice)<br>Clone a reference speaker's tone and control speech style across languages using a downloadable voice-conversion and synthesis pipeline. | ElevenLabs, Murf | **LOCAL**<br>Python environment, downloaded checkpoints, reference speech, and the documented base TTS dependencies. | Requires assembling the documented pipeline; voice cloning and base speech synthesis are separate stages rather than a finished narration editor. [Docs](https://github.com/myshell-ai/OpenVoice#how-to-use) |
| [Piper](https://github.com/OHF-Voice/piper1-gpl)<br>Run fast neural speech synthesis locally through command-line tools, a Python API, or a small self-managed web server. | ElevenLabs, Murf, Speechify | **LOCAL**<br>Install piper-tts and download a suitable voice model plus its configuration. | Voice rights vary and may depend on earlier training datasets; inspect each MODEL_CARD and lineage before commercial use or redistribution. [Docs](https://github.com/OHF-Voice/piper1-gpl) |

<a name="transcription"></a>

## Transcription & dictation

| Tool & task | Subscription workflow | Free path & setup | Practical limitation |
|---|---|---|---|
| [Buzz](https://github.com/chidiwilliams/buzz)<br>Transcribe audio, video, and microphone input offline in a desktop interface, then review text and export subtitle files. | Descript, Otter | **LOCAL**<br>Windows, Linux, or Apple Silicon Mac; downloadable speech models and adequate local memory. | Local transcription performance depends on hardware; current macOS releases require Apple Silicon, with older builds needed for Intel Macs. [Docs](https://github.com/chidiwilliams/buzz#installation) |
| [Handy](https://handy.computer/)<br>Dictate into text fields using a keyboard shortcut and offline speech recognition on Windows, macOS, or Linux. | Superwhisper, Wispr Flow | **LOCAL**<br>Desktop application, microphone, downloaded recognition model, and operating-system permissions for recording and text insertion. | Recognition quality and latency depend on model and hardware; Wayland users must configure global shortcuts through their desktop environment. [Docs](https://github.com/cjpais/Handy#quick-start) |
| [Vibe](https://github.com/thewh1teagle/vibe)<br>Batch-transcribe audio and video on your computer, capture system audio, and export transcripts in common document and subtitle formats. | Descript, Otter | **LOCAL**<br>Windows, macOS, or Linux; downloaded speech models; optional GPU acceleration. | Core transcription is local; Claude summaries require separate API access, while local summary analysis requires an Ollama model. [Docs](https://github.com/thewh1teagle/vibe) |
| [Whisper](https://github.com/openai/whisper)<br>Transcribe multilingual audio files and translate speech into English with downloadable recognition models and a simple command-line interface. | Descript, Otter | **LOCAL**<br>Python/PyTorch, FFmpeg, model downloads, and CPU or compatible GPU. | This is a transcription engine rather than a meeting assistant; accuracy and speed vary by language, audio quality, and model size. [Docs](https://github.com/openai/whisper#setup) |
| [Whisper Web](https://huggingface.co/spaces/Xenova/whisper-web)<br>Transcribe audio directly inside a browser using downloaded speech models and local processing. | Descript, Otter | **LOCAL**<br>Modern browser; model download and device memory | A browser transcription demo, not a meeting bot or collaborative editor; large files and slower devices can struggle. [Docs](https://huggingface.co/spaces/Xenova/whisper-web) |
| [whisper.cpp](https://github.com/ggml-org/whisper.cpp)<br>Run Whisper transcription efficiently on local CPUs, Apple Silicon, and other supported accelerators through a portable C/C++ implementation. | Descript, Otter | **LOCAL**<br>Downloaded converted Whisper model; prebuilt binary or CMake build tools; optional device-specific acceleration. | Primarily a command-line engine and integration toolkit; model downloads, local processing time, and application setup remain your responsibility. [Docs](https://github.com/ggml-org/whisper.cpp#quick-start) |
| [WhisperX](https://github.com/m-bain/whisperX)<br>Produce transcripts with word-level timestamps and optional speaker labels using a local speech-recognition, alignment, and diarization pipeline. | Descript, Otter | **LOCAL**<br>Python, FFmpeg, speech/alignment models; CUDA for GPU acceleration or CPU mode; diarization needs a Hugging Face token. | Diarization requires accepting model terms; overlapping speech remains difficult, and alignment support depends on language-specific models. [Docs](https://github.com/m-bain/whisperX) |

<a name="music"></a>

## Music generation

| Tool & task | Subscription workflow | Free path & setup | Practical limitation |
|---|---|---|---|
| [ACE-Step 1.5](https://github.com/ACE-Music/ACE-Step-1.5)<br>Generate songs from descriptions and lyrics, then experiment with reference audio, selective edits, accompaniment, and local customization. | Suno, Udio | **LOCAL**<br>Python 3.11-3.12 and downloaded models; CUDA recommended, with MPS, ROCm, Intel XPU, and CPU routes. | Local generation needs your hardware and model storage; speed depends on device, duration, model configuration, and generation settings. [Docs](https://github.com/ACE-Music/ACE-Step-1.5) |
| [MusicGen](https://github.com/facebookresearch/audiocraft)<br>Generate musical ideas from text or melody references with Meta's downloadable models and the AudioCraft Python toolkit. | Suno, Udio | **LOCAL**<br>Python/PyTorch and GPU; official guide recommends 16 GB VRAM, with smaller models for shorter clips. | Weights are CC-BY-NC 4.0 for non-commercial use; this music-generation toolkit does not provide a polished lyric-to-song subscription workflow. [Docs](https://github.com/facebookresearch/audiocraft/blob/main/docs/MUSICGEN.md) |
| [Stable Audio Open](https://huggingface.co/stabilityai/stable-audio-open-1.0)<br>Generate short stereo sound effects, textures, and musical samples from text through downloadable weights and local Python inference. | Suno, Udio | **LOCAL**<br>Python/PyTorch, stable-audio-tools or Diffusers, model downloads, and accepted Hugging Face model terms. | Outputs are limited to 47 seconds and lack realistic vocals; commercial use follows a separate Stability license with eligibility conditions. [Docs](https://huggingface.co/stabilityai/stable-audio-open-1.0#usage) |
| [YuE2](https://github.com/multimodal-art-projection/YuE)<br>Turn lyrics and a style prompt into a composed song with vocals, accompaniment, and an editable musical plan. | Suno, Udio | **LOCAL**<br>Linux, Python 3.12, and NVIDIA GPU with BF16 support and 24 GB VRAM. | Model weights have a separate license: individuals receive specified output-monetization permission, while companies need a commercial agreement for commercial use. [Docs](https://github.com/multimodal-art-projection/YuE#quick-start) |

<!-- catalog:end -->

## Before you switch

Try the alternative on a real task you already do. Check output quality, exports, and integrations you rely on before changing your paid plan. Local image, video, and audio models can need substantial memory or a GPU. Model weights and voice packs can have different licenses from the application code.

## Keep it useful

[Suggest a tool](https://github.com/beamnxw/ai-subscription-killers/issues/new?template=tool.yml) or [report changed access](https://github.com/beamnxw/ai-subscription-killers/issues/new?template=correction.yml). Contributions need an official source, a clear free route, and a concrete limitation. [Contribution guide](CONTRIBUTING.md).

Source review: **12 December 2026**. This is a documentation review, not a claim that every tool was installed or benchmarked. [Per-tool evidence](SOURCES.md) · [Catalog data](data/catalog.json).

Discovery credit: [nopaywall.io](https://nopaywall.io/alternatives). Thanks to the authors and maintainers of every linked project. This repository curates their work; each project keeps its own license and terms. [License](LICENSE).

