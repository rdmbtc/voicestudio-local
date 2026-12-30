# Commercial-Friendly Model Picks Inside VoiceStudio

VoiceStudio's desktop app is licensed under **AGPL-3.0** (with an optional closed-source VoiceStudio Pro license for client teams). Per the upstream README, neither app license overrides individual model weight licenses.

The default **OmniVoice** engine (`k2-fsa/OmniVoice` and `Serveurperso/OmniVoice-GGUF`), default **NLLB-200** translator, and **Fish Audio Drama-3** are non-commercial (`CC-BY-NC` / community non-commercial).

Before generating audio for monetized YouTube videos, podcasts, or client work, switch to a permissive upstream model in **Settings -> Model Manager**.

## Verified Permissive Engines (from `backend/config/model_licenses.json`, v0.6.3)

| Category | Model | Upstream License | Notes |
| :--- | :--- | :--- | :--- |
| Voice Cloning (Vulkan GGUF) | `Fun-CosyVoice3-0.5B-GGUF` | `Apache-2.0` | Runs locally on Vulkan iGPU/GPU without Python |
| Voice Cloning / TTS | `Qwen/Qwen3-TTS-12Hz-1.7B` | `Apache-2.0` | Strong multi-language TTS and cloning |
| Voice Cloning / TTS | `openbmb/VoxCPM2` | `Apache-2.0` | High-clarity local synthesis |
| Lightweight TTS | `KittenTTS-mini-0.8` | `Apache-2.0` | Fast CPU-friendly speech |
| Expressive TTS | `MOSS-TTS-Nano-100M` / `MOSS-TTS-v1.5` | `Apache-2.0` | Commercial-friendly TTS family |
| Sound Effects (Foley) | `MOSS-SoundEffect-v2.0` | `Apache-2.0` | Built-in local SFX generation |
| Speech-to-Text (ASR) | `Faster-Whisper Large-v3` | `MIT` | Local transcription and reference text |
| Speech-to-Text (Fast) | `Moonshine` | `MIT` | Lightweight real-time dictation |
| Lightweight TTS | `Ming-3.0-tts-0.5b` | `MIT` | Permissive MIT speech weights |

> Always check the upstream license badge displayed next to each download button inside VoiceStudio's Model Manager and run `python audit_model_licenses.py` against your installed `model_licenses.json` after updates.
