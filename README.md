# VoiceStudio Local Companion Kit (`debpalash/VoiceStudio`)

Companion scripts, verified benchmark notes, install commands, and a 96-model commercial license auditor from the **Dr RDM (`@rdmdev`)** review of [debpalash/VoiceStudio](https://github.com/debpalash/VoiceStudio) (`v0.6.3`).

## What VoiceStudio Does

VoiceStudio is a local, open-source desktop and Docker app that brings zero-shot voice cloning, voice design, 646-language SRT video dubbing, local sound effects, music generation, and an MCP server for coding agents onto your own machine with zero monthly per-character bills.

## Quick Install Commands

### Windows (PowerShell)
```powershell
irm https://voicestudio.sh/install.ps1 | iex
```
Or download the signed `.exe` directly from [GitHub Releases](https://github.com/debpalash/VoiceStudio/releases).

### macOS & Linux
```bash
curl -fsSL https://voicestudio.sh/install | sh
```
Or via Homebrew on macOS:
```bash
brew install --cask debpalash/tap/voicestudio
```

### Docker Self-Hosted Web Server (`localhost:3900`)
```bash
docker run -d -p 127.0.0.1:3900:3900 ghcr.io/debpalash/voicestudio:stable
```

## Real Hardware Benchmarks (Tested on v0.6.3)

Tested on a budget Windows 11 laptop (`Intel Core i3-1005G1`, 2 cores, `Intel UHD Graphics`, 0 GB dedicated VRAM) using the bundled `omnivoice-tts-windows-x86_64.exe` native C++ GGML runtime and `Serveurperso/OmniVoice-GGUF` `Q4_K_M` (`388.6 MB` LM + `240.8 MB` codec = `629.4 MB` total):

| Mode | Hardware | MaskGIT Steps | Measured Speed |
| :--- | :--- | :---: | :--- |
| Forced CPU (`GGML_BACKEND=CPU`) | 2-core Intel Core i3 | 32 | `~6.05s/step` (~196s for 6.4s speech) |
| Auto Vulkan (`Vulkan0`, `fp16: 1`) | Intel UHD Integrated GPU | 32 | `133.61s` (`4.06s/step`, **1.5x faster than CPU**) |
| Fast Draft Vulkan (`--steps 16`) | Intel UHD Integrated GPU | 16 | `43.82s` (`RTF 10.74x`, 3.99s speech) |
| Cloud CUDA GPU (`Tesla T4`) | Free Kaggle T4 GPU | — | `~3.1s/clip` (Chatterbox-Turbo CUDA) |

### Two Practical Speed & Prompt Tips
1. **Keep voice-clone reference clips to 6–10 seconds.** Long 18s+ references expand attention sequence length (`Sref=452`, `S=818`) and slow down inference drastically on weak hardware. Always include the reference transcript so VoiceStudio caches the prompt cleanly in `prompt_cache/`.
2. **OmniVoice Voice Design uses 23 fixed English tags.** Free-form descriptions return an unsupported-item error. Combine comma-separated tags instead:
   ```bash
   --instruct "male, young adult, american accent, low pitch"
   ```

## Audit Your Installed Models Before Commercial Publishing

VoiceStudio itself is `AGPL-3.0`, but neither the free app nor VoiceStudio Pro covers model weights. The default `OmniVoice` engine and `NLLB-200` dubbing translator are `CC-BY-NC` (non-commercial).

Run the included auditor against your installed `backend/config/model_licenses.json`:

```bash
python audit_model_licenses.py path/to/backend/config/model_licenses.json
python audit_model_licenses.py path/to/backend/config/model_licenses.json --only-safe
```

See [APACHE_MIT_ENGINES.md](./APACHE_MIT_ENGINES.md) for the full shortlist of permissive `Apache-2.0` and `MIT` engines (`Fun-CosyVoice3-0.5B-GGUF`, `Qwen3-TTS`, `VoxCPM2`, `MOSS-TTS`, `MOSS-SoundEffect-v2.0`, `KittenTTS`, `Faster-Whisper`).

## MCP Server Configuration (Claude Code / Cursor / OpenClaw)

Run VoiceStudio's built-in MCP server with file-mode output and path confinement:

```bash
export OMNIVOICE_MCP_BASE_PATH="/path/to/your/audio-workspace"
export OMNIVOICE_MCP_OUTPUT_MODE="files"
python -m backend.mcp_server
```

## Caveats & Upstream Status

- Swap away from the default `CC-BY-NC` OmniVoice weights before commercial publishing.
- Budget laptop integrated GPUs work for short drafts, while long narration benefits from an NVIDIA/Apple Silicon GPU or a free cloud T4 GPU.
- VoiceStudio ships frequent updates on GitHub. Always check the upstream repo for newer engines, fixes, and updated model licenses.

## Links
- Upstream repo: https://github.com/debpalash/VoiceStudio
- YouTube channel: https://www.youtube.com/@rdmdev
- X / Twitter (daily local AI guides): https://x.com/rdmnad
