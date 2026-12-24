# frontier-ai-200-radar

Live 200-repository Frontier AI Radar tracking active 2026 repositories across 8 domains. Seeded from the upstream parents of local forks under `drmysore/*` and supplemented live via the GitHub Search API sorted by stars.

- **Last fetched:** `2026-12-24T17:10:22Z` (2026-12-24)
- **Total unique repositories:** `200` (`43` seeded from local forks, `157` from live GitHub search)
- **Dataset:** [`data/radar.json`](data/radar.json)
- **Generator:** [`scripts/build_radar.py`](scripts/build_radar.py)

## Category Summary

| Category | Total | Local Fork Seeds | Top Repo (Stars) |
| --- | ---: | ---: | --- |
| [LLM Inference](#llm-inference) | 25 | 9 | [vllm-project/vllm](https://github.com/vllm-project/vllm) (99,524) |
| [GPU Kernels](#gpu-kernels) | 25 | 4 | [Dao-AILab/flash-attention](https://github.com/Dao-AILab/flash-attention) (25,475) |
| [Speculative/Edge](#speculativeedge) | 25 | 17 | [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp) (140,514) |
| [JEPA & World Models](#jepa--world-models) | 25 | 5 | [NVIDIA/cosmos](https://github.com/NVIDIA/cosmos) (12,699) |
| [RLVR/Reasoning](#rlvrreasoning) | 25 | 3 | [hiyouga/LlamaFactory](https://github.com/hiyouga/LlamaFactory) (76,703) |
| [Frontier Architectures](#frontier-architectures) | 25 | 3 | [deepspeedai/DeepSpeed](https://github.com/deepspeedai/DeepSpeed) (43,505) |
| [AI Agents](#ai-agents) | 25 | 1 | [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness) (299,769) |
| [Evaluation](#evaluation) | 25 | 1 | [ifixai-ai/iFixAi](https://github.com/ifixai-ai/iFixAi) (47,353) |

## LLM Inference

| # | Repository | Stars | Created | Pushed | Source | Description |
| ---: | --- | ---: | :---: | :---: | :---: | --- |
| 1 | [vllm-project/vllm](https://github.com/vllm-project/vllm) | 99,524 | 2023-02-09 | 2026-12-24 | search | A high-throughput and memory-efficient inference and serving engine for LLMs |
| 2 | [deepseek-ai/DeepInfer](https://github.com/deepseek-ai/DeepInfer) | 28,230 | 2026-10-16 | 2026-12-16 | local fork | DeepInfer: High-performance, large-scale inference framework for DeepSeek models |
| 3 | [mlc-ai/web-llm](https://github.com/mlc-ai/web-llm) | 19,506 | 2023-04-13 | 2026-12-12 | search | High-performance In-browser LLM Inference Engine |
| 4 | [FlashML-org/FreeToken](https://github.com/FlashML-org/FreeToken) | 18,146 | 2026-07-20 | 2026-12-18 | local fork | FreeToken brings datacenter-scale model serving to your desktop. Run massive models locally, fast and efficiently. |
| 5 | [alibaba/MNN](https://github.com/alibaba/MNN) | 16,844 | 2019-04-15 | 2026-12-24 | search | MNN: A blazing-fast, lightweight inference engine battle-tested by Alibaba, powering high-performance on-device LLMs and Edge AI. |
| 6 | [openvinotoolkit/openvino](https://github.com/openvinotoolkit/openvino) | 13,927 | 2018-10-15 | 2026-12-24 | search | OpenVINO™ is an open source toolkit for optimizing and deploying AI inference |
| 7 | [Lightning-AI/litgpt](https://github.com/Lightning-AI/litgpt) | 13,801 | 2023-05-04 | 2026-12-09 | search | 20+ high-performance LLMs with recipes to pretrain, finetune and deploy at scale. |
| 8 | [LMCache/LMCache](https://github.com/LMCache/LMCache) | 12,687 | 2024-05-28 | 2026-12-24 | local fork | LMCache: Supercharge Your LLM with the Fastest KV Cache Layer |
| 9 | [bentoml/OpenLLM](https://github.com/bentoml/OpenLLM) | 12,637 | 2023-04-19 | 2026-12-21 | search | Run any open-source LLMs, such as DeepSeek and Llama, as OpenAI compatible API endpoint in the cloud. |
| 10 | [ai-dynamo/dynamo](https://github.com/ai-dynamo/dynamo) | 8,766 | 2025-03-03 | 2026-12-24 | search | A Datacenter Scale Distributed Inference Serving Framework |
| 11 | [InternLM/lmdeploy](https://github.com/InternLM/lmdeploy) | 8,180 | 2023-06-15 | 2026-12-24 | search | LMDeploy is a toolkit for compressing, deploying, and serving LLMs. |
| 12 | [kvcache-ai/Mooncake](https://github.com/kvcache-ai/Mooncake) | 7,359 | 2024-06-25 | 2026-12-24 | local fork | Mooncake is the serving platform for Kimi, a leading LLM service provided by Moonshot AI. |
| 13 | [lemonade-sdk/lemonade](https://github.com/lemonade-sdk/lemonade) | 6,514 | 2025-05-15 | 2026-12-24 | search | Lemonade helps users discover and run local AI apps by serving optimized LLMs right from their own GPUs and NPUs. Join our discord: https://discord.gg/5xXzkMu8Zk |
| 14 | [kserve/kserve](https://github.com/kserve/kserve) | 6,353 | 2019-03-27 | 2026-12-23 | search | Standardized Distributed Generative and Predictive AI Inference Platform for Scalable, Multi-Framework Deployment on Kubernetes |
| 15 | [gpustack/gpustack](https://github.com/gpustack/gpustack) | 6,286 | 2024-05-11 | 2026-12-24 | search | A GPU cluster manager for high-performance AI model serving (vLLM, SGLang) and on-demand SSH-accessible GPU instances. |
| 16 | [cactus-compute/jacobi](https://github.com/cactus-compute/jacobi) | 6,217 | 2025-04-23 | 2026-12-21 | search | ML framework for Rust via XLA/PJRT for all backends. |
| 17 | [Michael-A-Kuykendall/shimmy](https://github.com/Michael-A-Kuykendall/shimmy) | 6,059 | 2025-08-28 | 2026-11-12 | search | ⚡ Pure-Rust WebGPU inference engine — OpenAI-API compatible, GGUF native, runs on any GPU. No Python. No llama.cpp. Single binary. |
| 18 | [llm-d/llm-d](https://github.com/llm-d/llm-d) | 5,537 | 2025-04-29 | 2026-12-24 | local fork | State of the art inference performance with modern accelerators on Kubernetes |
| 19 | [mw00/project-maya](https://github.com/mw00/project-maya) | 4,466 | 2026-10-06 | 2026-12-24 | search | Run 26B-748B open MoE models locally across VRAM, RAM & NVMe on NVIDIA, AMD & Intel Arc (from 8 GB VRAM). Browser dashboard, OpenAI/Anthropic APIs, Linux & Windows. |
| 20 | [AtomicBot-ai/Atomic-Chat](https://github.com/AtomicBot-ai/Atomic-Chat) | 4,409 | 2026-03-31 | 2026-12-24 | search | Atomic is a Local AI app and inference engine for agents. Run open-weight LLMs locally — private, 100% offline on your computer. |
| 21 | [ModelTC/LightLLM](https://github.com/ModelTC/LightLLM) | 4,395 | 2023-07-22 | 2026-12-24 | search | LightLLM is a Python-based LLM (Large Language Model) inference and serving framework, notable for its lightweight design, easy scalability, and high-speed performance. |
| 22 | [Covex-Code/covex-neuron](https://github.com/Covex-Code/covex-neuron) | 3,444 | 2026-12-05 | 2026-12-24 | local fork | Performance-engineered production LLM inference engine and NKI kernel stack for AWS Trainium, built on vLLM. |
| 23 | [lightseekorg/tokenspeed](https://github.com/lightseekorg/tokenspeed) | 3,136 | 2026-05-06 | 2026-12-24 | local fork | TokenSpeed is a speed-of-light LLM inference engine. |
| 24 | [ai-dynamo/nixl](https://github.com/ai-dynamo/nixl) | 1,436 | 2025-03-05 | 2026-12-24 | local fork | NVIDIA Inference Xfer Library (NIXL) |
| 25 | [cloudflareresearch/infire](https://github.com/cloudflareresearch/infire) | 189 | 2026-11-26 | 2026-12-10 | local fork | — |

## GPU Kernels

| # | Repository | Stars | Created | Pushed | Source | Description |
| ---: | --- | ---: | :---: | :---: | :---: | --- |
| 1 | [Dao-AILab/flash-attention](https://github.com/Dao-AILab/flash-attention) | 25,475 | 2022-05-19 | 2026-12-23 | local fork | Fast and memory-efficient exact attention |
| 2 | [deepseek-ai/FlashMLA](https://github.com/deepseek-ai/FlashMLA) | 13,384 | 2025-02-21 | 2026-12-02 | local fork | FlashMLA: Efficient Multi-head Latent Attention Kernels |
| 3 | [NVIDIA/cutlass](https://github.com/NVIDIA/cutlass) | 10,873 | 2017-11-30 | 2026-12-22 | search | CUDA Templates and Python DSLs for High-Performance Linear Algebra |
| 4 | [NVIDIA/cuda-samples](https://github.com/NVIDIA/cuda-samples) | 9,876 | 2018-03-27 | 2026-11-04 | search | Samples for CUDA Developers which demonstrates features in CUDA Toolkit |
| 5 | [deepseek-ai/DeepGEMM](https://github.com/deepseek-ai/DeepGEMM) | 9,298 | 2025-02-13 | 2026-11-26 | search | DeepGEMM: clean and efficient BLAS kernel library on GPU |
| 6 | [tile-ai/tilelang](https://github.com/tile-ai/tilelang) | 9,171 | 2024-10-03 | 2026-12-24 | local fork | Domain-specific language designed to streamline the development of high-performance GPU/CPU/Accelerators kernels |
| 7 | [flashinfer-ai/flashinfer](https://github.com/flashinfer-ai/flashinfer) | 7,170 | 2023-07-22 | 2026-12-23 | local fork | FlashInfer: Kernel Library for LLM Serving |
| 8 | [linkedin/Liger-Kernel](https://github.com/linkedin/Liger-Kernel) | 6,745 | 2024-08-06 | 2026-12-16 | search | Efficient Triton Kernels for LLM Training |
| 9 | [Rust-GPU/rust-cuda](https://github.com/Rust-GPU/rust-cuda) | 5,448 | 2021-10-17 | 2026-09-30 | search | Ecosystem of libraries and tools for writing and executing fast GPU code fully in Rust. |
| 10 | [thu-ml/SageAttention](https://github.com/thu-ml/SageAttention) | 4,056 | 2024-10-03 | 2026-12-04 | search | [ICLR2025, ICML2025, NeurIPS2025 Spotlight] Quantized Attention achieves speedup of 2-5x compared to FlashAttention, without losing end-to-end metrics across language, image,... |
| 11 | [thu-ml/TurboDiffusion](https://github.com/thu-ml/TurboDiffusion) | 3,880 | 2025-12-06 | 2026-11-04 | search | TurboDiffusion: 100–200× Acceleration for Video Diffusion Models |
| 12 | [HazyResearch/ThunderKittens](https://github.com/HazyResearch/ThunderKittens) | 3,846 | 2024-03-04 | 2026-12-22 | search | Tile primitives for speedy kernels |
| 13 | [NVIDIA/cccl](https://github.com/NVIDIA/cccl) | 2,619 | 2020-09-17 | 2026-12-23 | search | CUDA Core Compute Libraries |
| 14 | [chelsea0x3b/cudarc](https://github.com/chelsea0x3b/cudarc) | 1,263 | 2022-09-16 | 2026-09-24 | search | Safe rust wrapper around CUDA toolkit |
| 15 | [NVIDIA/cudnn-frontend](https://github.com/NVIDIA/cudnn-frontend) | 1,031 | 2021-01-22 | 2026-12-24 | search | cuDNN Frontend is NVIDIA's modern, open-source entry point to the cuDNN library and a growing collection of high-performance open-source kernels. |
| 16 | [NVIDIA/nvbench](https://github.com/NVIDIA/nvbench) | 961 | 2021-03-03 | 2026-12-04 | search | CUDA Kernel Benchmarking Library |
| 17 | [flashrt-project/FlashRT](https://github.com/flashrt-project/FlashRT) | 880 | 2026-04-28 | 2026-12-24 | search | FlashRT is a high-performance realtime inference engine for small-batch, latency-sensitive AI workloads. The flagship integration is production VLA control for Pi0, Pi0.5,... |
| 18 | [pegainfer-project/pegainfer](https://github.com/pegainfer-project/pegainfer) | 772 | 2026-02-17 | 2026-12-23 | search | Pure Rust + CUDA LLM inference engine — no PyTorch, OpenAI-compatible, serves Qwen3 to Kimi-K2 |
| 19 | [deepseek-ai/DeepGEMM-Ascend](https://github.com/deepseek-ai/DeepGEMM-Ascend) | 697 | 2026-09-29 | 2026-11-26 | search | DeepGEMM-Ascend: clean and efficient matrix multiplication kernel library for Huawei Ascend NPUs |
| 20 | [inclusionAI/cuLA](https://github.com/inclusionAI/cuLA) | 566 | 2026-04-02 | 2026-12-23 | search | CUDA kernels for linear attention variants, written in CuTe DSL and CUTLASS C++. |
| 21 | [KernelTuner/kernel_tuner](https://github.com/KernelTuner/kernel_tuner) | 431 | 2016-03-28 | 2026-12-24 | search | Kernel Tuner |
| 22 | [openxla/tokamax](https://github.com/openxla/tokamax) | 360 | 2025-04-25 | 2026-12-24 | search | Tokamax: A GPU and TPU kernel library. |
| 23 | [pegainfer-project/kern](https://github.com/pegainfer-project/kern) | 278 | 2026-08-29 | 2026-12-12 | search | Model-agnostic GPU runtime for LLM inference in Rust. Ship models as verified manifests + CUDA kernels — run standalone or drop into vLLM & SGLang. |
| 24 | [turbo-tan/tqllm](https://github.com/turbo-tan/tqllm) | 227 | 2026-10-02 | 2026-12-24 | search | Fast C++ LLM inference engine for NVIDIA (CUDA), Apple Silicon (Metal) and AMD (Vulkan): Qwen4, DeepSeek-V4.1-Flash, Qwen3.8, Gemma 4, Inkling-2, GLM and MiniMax on your own... |
| 25 | [IST-DASLab/qutlass](https://github.com/IST-DASLab/qutlass) | 207 | 2025-06-24 | 2026-09-02 | search | QuTLASS: CUTLASS-Powered Quantized BLAS for Deep Learning |

## Speculative/Edge

| # | Repository | Stars | Created | Pushed | Source | Description |
| ---: | --- | ---: | :---: | :---: | :---: | --- |
| 1 | [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp) | 140,514 | 2023-03-10 | 2026-12-24 | local fork | LLM inference in C/C++ |
| 2 | [Niko1221/Strata](https://github.com/Niko1221/Strata) | 68,742 | 2026-09-24 | 2026-12-23 | local fork | Big AI models on any consumer hardware: one-click install for Windows / Linux / Mac. Strata inference engine supports all Intel, AMD, Nvidia and Apple hardware. |
| 3 | [JustVugg/colibri](https://github.com/JustVugg/colibri) | 57,589 | 2026-07-01 | 2026-12-24 | local fork | A hierarchical inference engine for frontier MoE models: hot experts on the GPU (CUDA, Vulkan), warm ones in RAM, cold ones streamed from NVMe. Written in C, runs on the... |
| 4 | [jundot/omlx](https://github.com/jundot/omlx) | 26,231 | 2026-02-13 | 2026-12-23 | local fork | LLM inference server with continuous batching & SSD caching for Apple Silicon — managed from the macOS menu bar |
| 5 | [antirez/ds4](https://github.com/antirez/ds4) | 25,275 | 2026-05-06 | 2026-12-19 | local fork | DeepSeek 4 Flash and PRO local inference engine for Metal, CUDA and ROCm |
| 6 | [magnitudedev/magnitude](https://github.com/magnitudedev/magnitude) | 24,923 | 2026-06-12 | 2026-12-24 | local fork | Open source inference engine that spreads models across your GPU, RAM, and SSD so they run on everyday Macs and PCs. Works on Apple Silicon, NVIDIA, AMD, Intel, or just a CPU. |
| 7 | [FareedKhan-dev/kimi-k3-in-c](https://github.com/FareedKhan-dev/kimi-k3-in-c) | 13,579 | 2026-08-01 | 2026-11-16 | local fork | A 2.78-trillion-parameter Kimi K3 running inference on a single CPU in 8.24 GB of RAM. Portable C99: no BLAS, no framework, no GPU. |
| 8 | [jesdga95/basalt](https://github.com/jesdga95/basalt) | 9,769 | 2026-10-06 | 2026-12-24 | local fork | Local inference engine optimized for NVIDIA Blackwell |
| 9 | [ml-explore/mlx-lm](https://github.com/ml-explore/mlx-lm) | 8,069 | 2025-03-11 | 2026-12-17 | local fork | Run LLMs with MLX |
| 10 | [drumih/turbo-fieldfare](https://github.com/drumih/turbo-fieldfare) | 7,511 | 2026-07-17 | 2026-11-24 | local fork | Gemma 4 26B-A4B inference in ~2 GB of RAM on any M-series MacBook |
| 11 | [deepseek-ai/DeepSpec](https://github.com/deepseek-ai/DeepSpec) | 7,372 | 2026-06-26 | 2026-07-09 | search | DeepSpec: a full-stack codebase for training and evaluating speculative decoding algorithms |
| 12 | [mizorewww/laya-mlx](https://github.com/mizorewww/laya-mlx) | 7,160 | 2026-09-19 | 2026-12-12 | local fork | Native MLX runtime for Laya typed decision models — 7–14 ms short decisions on M3 Max. No text generation, PyTorch, or cloud API. |
| 13 | [FlashML-org/FreeVideo](https://github.com/FlashML-org/FreeVideo) | 6,605 | 2026-09-13 | 2026-12-24 | local fork | Make videos on the computer you already own. FreeVideo runs MiniMax H3 in as little as 8 GB of VRAM and 16 GB of RAM, and adapts its acceleration path to your hardware. |
| 14 | [z-lab/dflash](https://github.com/z-lab/dflash) | 6,335 | 2026-01-04 | 2026-12-02 | local fork | DFlash: Block Diffusion for Flash Speculative Decoding |
| 15 | [NVIDIA/Model-Optimizer](https://github.com/NVIDIA/Model-Optimizer) | 5,862 | 2024-04-23 | 2026-12-24 | search | A unified library of SOTA model optimization techniques like quantization, distillation, pruning, neural architecture search, speculative decoding, etc. It compresses deep... |
| 16 | [0xShug0/audio.cpp](https://github.com/0xShug0/audio.cpp) | 5,117 | 2026-06-23 | 2026-12-24 | local fork | An all-in-one, pure C++ inference engine for audio models, powered by ggml. Supports TTS, STT, VAD, voice conversion, music generation, and more, with highly optimized... |
| 17 | [incoai/splash](https://github.com/incoai/splash) | 4,911 | 2026-09-18 | 2026-12-23 | local fork | A local inference engine for Apple silicon, built around the model. |
| 18 | [raullenchai/Rapid-MLX](https://github.com/raullenchai/Rapid-MLX) | 4,293 | 2026-02-25 | 2026-12-24 | search | Rapid-MLX is an open-source (Apache 2.0) OpenAI- and Anthropic-compatible LLM inference server for Apple Silicon, built on MLX, focused on reliable tool calling for coding... |
| 19 | [simplexai-labs/PolyStrata](https://github.com/simplexai-labs/PolyStrata) | 3,124 | 2026-10-06 | 2026-12-24 | search | Run large AI models on your own PC: Qwen3.8-Flash-Next on Strata's engine, and GLM 5.3 Flash, DeepSeek V4 Flash, LFM2.5, Qwen3.6, Ornith 1.5, Gemma 4, Tiel Coder and MiniCPM-V... |
| 20 | [Luce-Org/lucebox](https://github.com/Luce-Org/lucebox) | 3,092 | 2026-04-03 | 2026-12-23 | search | Lucebox inference engine for heterogeneous hardware & consumer GPUs |
| 21 | [youssofal/MTPLX](https://github.com/youssofal/MTPLX) | 3,059 | 2026-05-02 | 2026-12-22 | search | The project that brought MTP to the Mac, rebuilt in custom Metal. Run Qwen4-35B-A3B (Qwen 4 35B) at up to 274 tok/s lossless / 300 S-Mode on M5 Ultra and 203 lossless / 226... |
| 22 | [syv-ai/HyperQwen](https://github.com/syv-ai/HyperQwen) | 2,900 | 2026-08-15 | 2026-12-14 | search | Serve large Qwen models fast on the GPUs you actually own. Qwen3.8-27B on a single 24 GB card with vLLM: 127 tok/s single-user (381 when the answer quotes the prompt), ~1,035... |
| 23 | [ashhart/TensorFold](https://github.com/ashhart/TensorFold) | 2,857 | 2026-06-19 | 2026-12-24 | local fork | LLM Inference Engine for Metal, CUDA and Vulkan. |
| 24 | [SafeAILab/EAGLE](https://github.com/SafeAILab/EAGLE) | 2,599 | 2023-12-07 | 2026-02-20 | search | Official Implementation of EAGLE-1 (ICML'24), EAGLE-2 (EMNLP'24), and EAGLE-3 (NeurIPS'25). |
| 25 | [sgl-project/SpecForge](https://github.com/sgl-project/SpecForge) | 1,341 | 2025-06-09 | 2026-12-24 | local fork | Train speculative decoding models effortlessly and port them smoothly to SGLang serving. |

## JEPA & World Models

| # | Repository | Stars | Created | Pushed | Source | Description |
| ---: | --- | ---: | :---: | :---: | :---: | --- |
| 1 | [NVIDIA/cosmos](https://github.com/NVIDIA/cosmos) | 12,699 | 2024-12-30 | 2026-12-23 | search | NVIDIA Cosmos is an open platform of world models, datasets, and tools that enables developers to build Physical AI for robots, autonomous vehicles, smart infrastructure, and more. |
| 2 | [NVlabs/Sana](https://github.com/NVlabs/Sana) | 10,069 | 2024-10-11 | 2026-12-24 | search | SANA & Sol: Efficient Generative Models and Full-Stack Training & Inference Engines for Image, Video, World Modeling and Robotics |
| 3 | [deeplethe/utopia](https://github.com/deeplethe/utopia) | 7,160 | 2026-08-07 | 2026-12-24 | search | World's first open-source enterprise world model. |
| 4 | [facebookresearch/vjepa2](https://github.com/facebookresearch/vjepa2) | 5,070 | 2025-04-25 | 2026-10-29 | local fork | PyTorch code and models for VJEPA2 self-supervised learning from video. |
| 5 | [lucas-maes/le-wm](https://github.com/lucas-maes/le-wm) | 4,736 | 2026-03-13 | 2026-05-26 | local fork | Official code base for LeWorldModel: Stable End-to-End Joint-Embedding Predictive Architecture from Pixels |
| 6 | [Robbyant/lingbot-world](https://github.com/Robbyant/lingbot-world) | 4,617 | 2026-01-28 | 2026-07-09 | search | Advancing Open-source World Models |
| 7 | [danijar/dreamerv3](https://github.com/danijar/dreamerv3) | 4,081 | 2023-01-14 | 2026-10-04 | search | Mastering Diverse Domains through World Models |
| 8 | [lightly-ai/lightly](https://github.com/lightly-ai/lightly) | 3,849 | 2020-10-13 | 2026-12-16 | search | A python library for self-supervised learning and latent world models on images. |
| 9 | [DAXIAORobotics/kairos](https://github.com/DAXIAORobotics/kairos) | 3,327 | 2025-12-02 | 2026-09-15 | search | Official code for world model Kairos |
| 10 | [SkyworkAI/Matrix-Game](https://github.com/SkyworkAI/Matrix-Game) | 3,092 | 2025-05-06 | 2026-10-29 | search | Matrix-Game 4.0: Streaming Neural Rendering for Playable Games |
| 11 | [Tencent-Hunyuan/HunyuanWorld-1.0](https://github.com/Tencent-Hunyuan/HunyuanWorld-1.0) | 3,054 | 2025-07-18 | 2026-04-15 | search | Generating Immersive, Explorable, and Interactive 3D Worlds from Words or Pixels with Hunyuan3D World Model |
| 12 | [nv-tlabs/lyra](https://github.com/nv-tlabs/lyra) | 3,041 | 2025-09-09 | 2026-07-20 | search | Project Lyra: Open Generative 3D World Models |
| 13 | [Tencent-Hunyuan/HY-World-2.0](https://github.com/Tencent-Hunyuan/HY-World-2.0) | 3,019 | 2026-04-10 | 2026-08-12 | search | HY-World 2.0: A Multi-Modal World Model for Reconstructing, Generating, and Simulating 3D Worlds |
| 14 | [NVlabs/LongLive](https://github.com/NVlabs/LongLive) | 2,988 | 2025-09-22 | 2026-12-20 | search | Agentic, Robotic, Transferable, Infra-native, Interactive Long Video Gen |
| 15 | [open-gigaai/giga-brain-0](https://github.com/open-gigaai/giga-brain-0) | 2,683 | 2025-09-26 | 2026-09-09 | search | GigaBrain-0: A World Model-Powered Vision-Language-Action Model |
| 16 | [HybridRobotics/supermimic](https://github.com/HybridRobotics/supermimic) | 2,494 | 2026-11-10 | 2026-12-19 | search | Humanoid whole-body motion tracking with one differentiable world model. |
| 17 | [galilai-group/stable-worldmodel](https://github.com/galilai-group/stable-worldmodel) | 2,358 | 2025-06-27 | 2026-10-02 | search | A platform for reproducible world model research and evaluation |
| 18 | [PKU-YuanGroup/Helios](https://github.com/PKU-YuanGroup/Helios) | 2,319 | 2026-03-02 | 2026-11-01 | search | [TPAMI 2026🔥] Helios: Real Real-Time Long Video Generation Model |
| 19 | [Robbyant/lingbot-va](https://github.com/Robbyant/lingbot-va) | 2,020 | 2026-01-29 | 2026-07-09 | search | [RSS 2026] Causal video-action world model for generalist robot control |
| 20 | [Thinklab-SJTU/Bench2Drive](https://github.com/Thinklab-SJTU/Bench2Drive) | 1,995 | 2024-04-23 | 2026-11-16 | search | [NeurIPS 2024 Datasets and Benchmarks Track] Closed-Loop E2E-AD Benchmark Enhanced by World Model RL Expert |
| 21 | [boundless-large-model/boundless-world-model](https://github.com/boundless-large-model/boundless-world-model) | 1,807 | 2026-03-24 | 2026-09-09 | search | High-fidelity world models for general embodied intelligence, such as data engines and world simulators. |
| 22 | [Tencent-Hunyuan/HY-WorldPlay](https://github.com/Tencent-Hunyuan/HY-WorldPlay) | 1,650 | 2025-12-10 | 2026-11-25 | search | HY-World 1.5: A Systematic Framework for Interactive World Modeling with Real-Time Latency and Geometric Consistency |
| 23 | [galilai-group/lejepa](https://github.com/galilai-group/lejepa) | 1,449 | 2025-11-11 | 2026-01-25 | local fork | — |
| 24 | [nicklashansen/tdmpc2](https://github.com/nicklashansen/tdmpc2) | 1,025 | 2023-10-26 | 2026-10-20 | local fork | Code for "TD-MPC2: Scalable, Robust World Models for Continuous Control" |
| 25 | [MLO-lab/LeVJEPA](https://github.com/MLO-lab/LeVJEPA) | 304 | 2026-08-28 | 2026-12-04 | local fork | Efficient & Scalable Video Pretraining without the Heuristics |

## RLVR/Reasoning

| # | Repository | Stars | Created | Pushed | Source | Description |
| ---: | --- | ---: | :---: | :---: | :---: | --- |
| 1 | [hiyouga/LlamaFactory](https://github.com/hiyouga/LlamaFactory) | 76,703 | 2023-05-28 | 2026-12-24 | search | Unified Efficient Fine-Tuning of 100+ LLMs & VLMs (ACL 2024) |
| 2 | [verl-project/verl](https://github.com/verl-project/verl) | 24,661 | 2024-10-31 | 2026-12-24 | local fork | verl/HybridFlow: A Flexible and Efficient RL Post-Training Framework |
| 3 | [huggingface/trl](https://github.com/huggingface/trl) | 20,080 | 2020-03-27 | 2026-12-24 | local fork | Train transformer language models with reinforcement learning. |
| 4 | [modelscope/ms-swift](https://github.com/modelscope/ms-swift) | 16,365 | 2023-08-01 | 2026-12-24 | search | ModelScope's open-source LLM training framework: fine-tune and post-train 1000+ LLMs, multimodal and MoE models with SFT, LoRA, RLHF, GRPO and agentic RL on Megatron,... |
| 5 | [Farama-Foundation/Gymnasium](https://github.com/Farama-Foundation/Gymnasium) | 12,944 | 2022-09-08 | 2026-12-24 | local fork | A standard API for single-agent reinforcement learning environments, with popular reference environments and related utilities (formerly Gym) |
| 6 | [OpenPipe/ART](https://github.com/OpenPipe/ART) | 10,975 | 2025-03-10 | 2026-12-18 | search | Agent Reinforcement Trainer: train multi-step agents for real-world tasks using GRPO. Give your agents on-the-job training. Reinforcement learning for Qwen3.6, GPT-OSS, Llama,... |
| 7 | [oumi-ai/oumi](https://github.com/oumi-ai/oumi) | 9,452 | 2024-05-07 | 2026-12-24 | search | Easily fine-tune (SFT/RL), evaluate, and deploy Qwen, Gemma, or any open agentic LLM/VLM! |
| 8 | [om-ai-lab/VLM-R1](https://github.com/om-ai-lab/VLM-R1) | 6,041 | 2025-02-06 | 2026-07-07 | search | Solve Visual Understanding with Reinforced VLMs |
| 9 | [Gen-Verse/OpenClaw-RL](https://github.com/Gen-Verse/OpenClaw-RL) | 5,758 | 2026-02-26 | 2026-05-23 | search | OpenClaw-RL: Train any agent simply by talking |
| 10 | [Kiln-AI/Kiln](https://github.com/Kiln-AI/Kiln) | 5,359 | 2024-07-23 | 2026-12-24 | search | Build, Evaluate, and Optimize AI Systems. Includes evals, RAG, agents, fine-tuning, synthetic data generation, dataset management, MCP, and more. |
| 11 | [argilla-io/argilla](https://github.com/argilla-io/argilla) | 5,250 | 2021-04-28 | 2026-12-21 | search | Argilla is a collaboration tool for AI engineers and domain experts to build high-quality datasets |
| 12 | [argilla-io/distilabel](https://github.com/argilla-io/distilabel) | 3,500 | 2023-10-16 | 2026-12-21 | search | Distilabel is a framework for synthetic data and AI feedback for engineers who need fast, reliable and scalable pipelines based on verified research papers. |
| 13 | [SkyworkAI/Skywork-R1V](https://github.com/SkyworkAI/Skywork-R1V) | 3,174 | 2025-03-15 | 2026-07-29 | search | Skywork-R1V is an advanced multimodal AI model series developed by Skywork AI, specializing in vision-language reasoning. |
| 14 | [whitecircle/halo](https://github.com/whitecircle/halo) | 2,763 | 2026-08-26 | 2026-12-24 | search | Halo is an open-source framework built by White Circle for training large language and multimodal models |
| 15 | [yifan123/flow_grpo](https://github.com/yifan123/flow_grpo) | 2,625 | 2025-05-08 | 2026-05-07 | search | [NeurIPS 2025] An official implementation of Flow-GRPO: Training Flow Matching Models via Online RL |
| 16 | [langfengQ/verl-agent](https://github.com/langfengQ/verl-agent) | 2,491 | 2025-03-23 | 2026-06-09 | search | verl-agent is an extension of veRL, designed for training LLM/VLM agents via RL. verl-agent is also the official code for paper "Group-in-Group Policy Optimization for LLM... |
| 17 | [datawhalechina/agentic-rl-lab](https://github.com/datawhalechina/agentic-rl-lab) | 1,887 | 2026-07-06 | 2026-12-23 | search | Reproducing and studying RL algorithms for LLM agents, including GRPO, GSPO, DAPO, OPD, Search-R1, ReTool, ALFWorld and beyond. |
| 18 | [verl-project/verl-omni](https://github.com/verl-project/verl-omni) | 1,848 | 2026-04-21 | 2026-12-24 | search | Multimodal RL training framework for diffusion & omni models |
| 19 | [PKU-Alignment/safe-rlhf](https://github.com/PKU-Alignment/safe-rlhf) | 1,630 | 2023-05-15 | 2026-12-16 | search | Safe RLHF: Constrained Value Alignment via Safe Reinforcement Learning from Human Feedback |
| 20 | [ARahim3/mlx-tune](https://github.com/ARahim3/mlx-tune) | 1,501 | 2026-01-03 | 2026-06-23 | search | Fine-tune LLMs on your Mac with Apple Silicon. SFT, DPO, GRPO, Vision, TTS, STT, Embedding, and OCR fine-tuning — natively on MLX. Unsloth-compatible API. |
| 21 | [NVIDIA-NeMo/labs-molt](https://github.com/NVIDIA-NeMo/labs-molt) | 1,442 | 2026-06-23 | 2026-12-19 | search | A scalable, agentic-first, and HuggingFace-native RL framework for research (9k lines). |
| 22 | [xtreme1-io/xtreme1](https://github.com/xtreme1-io/xtreme1) | 1,404 | 2022-08-08 | 2026-09-29 | search | Xtreme1 is an all-in-one data labeling and annotation platform for multimodal data training and supports 3D LiDAR point cloud, image, and LLM. |
| 23 | [Tencent-Hunyuan/MixGRPO](https://github.com/Tencent-Hunyuan/MixGRPO) | 1,192 | 2025-07-29 | 2026-07-01 | search | [ECCV 2026] MixGRPO: Unlocking Flow-based GRPO Efficiency with Mixed ODE-SDE |
| 24 | [agentscope-ai/OpenJudge](https://github.com/agentscope-ai/OpenJudge) | 1,170 | 2025-07-08 | 2026-12-21 | search | OpenJudge: A Unified Framework for Holistic Evaluation and Quality Rewards |
| 25 | [china-qijizhifeng/agentic-harness-engineering](https://github.com/china-qijizhifeng/agentic-harness-engineering) | 1,019 | 2026-04-23 | 2026-10-30 | search | Official AHE code — Agentic Harness Engineering: observability-driven automatic evolution of coding-agent harnesses (concurrent w/ meta-harness). NexAU-AHE reaches 84.7% ± 2.1... |

## Frontier Architectures

| # | Repository | Stars | Created | Pushed | Source | Description |
| ---: | --- | ---: | :---: | :---: | :---: | --- |
| 1 | [deepspeedai/DeepSpeed](https://github.com/deepspeedai/DeepSpeed) | 43,505 | 2020-01-23 | 2026-12-24 | search | DeepSpeed is a deep learning optimization library that makes distributed training and inference easy, efficient, and effective. |
| 2 | [NVIDIA/Megatron-LM](https://github.com/NVIDIA/Megatron-LM) | 18,879 | 2019-03-21 | 2026-12-24 | search | Framework for distributed pre-training and post-training of generative AI models. |
| 3 | [BlinkDL/RWKV-LM](https://github.com/BlinkDL/RWKV-LM) | 14,816 | 2021-08-08 | 2026-12-24 | search | RWKV (pronounced RwaKuv) is an RNN with great LLM performance, which can also be directly trained like a GPT transformer (parallelizable). We are at RWKV-7 "Goose". So it's... |
| 4 | [BlinkDL/ChatRWKV](https://github.com/BlinkDL/ChatRWKV) | 9,469 | 2023-01-13 | 2026-07-19 | search | ChatRWKV is like ChatGPT but powered by RWKV (100% RNN) language model, and open source. |
| 5 | [josStorer/RWKV-Runner](https://github.com/josStorer/RWKV-Runner) | 6,511 | 2023-05-05 | 2026-11-02 | search | A RWKV management and startup tool, full automation, only 8MB. And provides an interface compatible with the OpenAI API. RWKV is a large language model that is fully open... |
| 6 | [fla-org/flash-linear-attention](https://github.com/fla-org/flash-linear-attention) | 6,175 | 2023-12-20 | 2026-12-24 | local fork | 🚀 Efficient implementations for emerging model architectures |
| 7 | [google-deepmind/gemma](https://github.com/google-deepmind/gemma) | 5,963 | 2024-02-20 | 2026-12-24 | local fork | Gemma open-weight LLM library, from Google DeepMind |
| 8 | [algorithmicsuperintelligence/optillm](https://github.com/algorithmicsuperintelligence/optillm) | 4,370 | 2024-08-22 | 2026-12-05 | search | Optimizing inference proxy for LLMs |
| 9 | [ZHZisZZ/dllm](https://github.com/ZHZisZZ/dllm) | 2,747 | 2025-09-14 | 2026-07-17 | search | dLLM: Simple Diffusion Language Modeling |
| 10 | [turboderp-org/exllamav3](https://github.com/turboderp-org/exllamav3) | 2,048 | 2025-04-06 | 2026-12-24 | search | An optimized quantization and inference library for running LLMs locally on modern consumer-class GPUs |
| 11 | [lucidrains/titans-pytorch](https://github.com/lucidrains/titans-pytorch) | 2,019 | 2025-01-08 | 2026-12-22 | local fork | Unofficial implementation of Titans, SOTA memory for transformers, in Pytorch |
| 12 | [Helldez/BigMoeOnEdge](https://github.com/Helldez/BigMoeOnEdge) | 1,720 | 2026-07-10 | 2026-12-24 | search | Run MoE models bigger than your RAM. Frontier-size MoE on a phone, laptop, edge. Lossless, on stock llama.cpp. An adaptive streaming optimizer. Any hardware, any OS, any model,... |
| 13 | [peonist-ai/halogen-flash-server](https://github.com/peonist-ai/halogen-flash-server) | 1,681 | 2026-08-26 | 2026-12-24 | search | Local inference that behaves like a frontier API: Qwen3.8-Flash-Next on AMD Strix Halo plus small NPU models, over the OpenAI and Anthropic APIs on one port. |
| 14 | [synchopate/llama-modchip](https://github.com/synchopate/llama-modchip) | 1,501 | 2026-10-29 | 2026-12-24 | search | Zero-GPU CPU and hybrid inference for 26B-763B MoE models (DeepSeek-V4.1 763B in 64 GB RAM, Qwen4, Qwen3.8 176B, Nemotron-30B, Monza-RS v3) with CPU-RAM MoE Cache, SF1Bit, and... |
| 15 | [RustingStudio/RustingStrata](https://github.com/RustingStudio/RustingStrata) | 1,230 | 2026-10-10 | 2026-12-24 | search | Pure-Rust LLM inference engine for GGUF (Qwen, DeepSeek, GLM, Hy4, Flint). Runs models bigger than your VRAM on CUDA and Vulkan, with MTP drafts and an OpenAI/Anthropic server.... |
| 16 | [Betelgeuse-AI/Betelgeuse](https://github.com/Betelgeuse-AI/Betelgeuse) | 1,118 | 2026-10-31 | 2026-12-24 | search | A custom fork for frontier-scale mixture-of-experts inference on an RTX 3060 with 12 GB VRAM, 16 GB system RAM and local NVMe. Betelgeuse keeps dense computation on the GPU and... |
| 17 | [wici-ai/inferssd](https://github.com/wici-ai/inferssd) | 1,077 | 2026-10-22 | 2026-12-24 | search | Run models larger than your RAM or VRAM by streaming MoE experts from SSD. Built on llama.cpp. |
| 18 | [microsoft/Tutel](https://github.com/microsoft/Tutel) | 1,030 | 2021-08-06 | 2026-11-06 | search | Tutel MoE: Optimized Mixture-of-Experts Library, Support GLM/Kimi/Gpt/DeepSeek/Qwen using FP8/NVFP4/MXFP4 |
| 19 | [Robbyant/lingbot-video](https://github.com/Robbyant/lingbot-video) | 1,007 | 2026-07-08 | 2026-09-17 | search | Scaling Mixture-of-Experts Video Pretraining for Embodied Intelligence |
| 20 | [ARahim3/kaggle-tpu-lab](https://github.com/ARahim3/kaggle-tpu-lab) | 850 | 2026-08-31 | 2026-10-06 | search | Frontier-class open models on a free Kaggle TPU v5e-8: GLM-5.3-Flash 320B MoE (~165 tok/s, our own JAX engine) and Qwen3.8-27B bf16 (~130 tok/s), 262k context, prefix caching.... |
| 21 | [prabanta-dev/janas](https://github.com/prabanta-dev/janas) | 812 | 2026-09-20 | 2026-12-16 | search | 37 tok/s from Qwen3-Next-80B (48 GB) on a 32 GB laptop, 24 without drafts vs 2.8 for llama.cpp; reading 62 vs 16 tok/s. Faster than llama.cpp on all 13 models compared in... |
| 22 | [QwenLM/FlashQLA](https://github.com/QwenLM/FlashQLA) | 800 | 2026-04-24 | 2026-12-24 | search | high-performance linear attention kernel library built on TileLang |
| 23 | [kuleshov-group/mdlm](https://github.com/kuleshov-group/mdlm) | 729 | 2024-06-07 | 2026-11-25 | search | [NeurIPS 2024] Simple and Effective Masked Diffusion Language Model |
| 24 | [leonickson1/Swiftlet](https://github.com/leonickson1/Swiftlet) | 696 | 2026-08-03 | 2026-12-23 | search | Swiftlet is a Swift and Metal runtime that runs large Qwen Mixture-of-Experts models locally on Apple devices by streaming expert weights from storage, enabling 35B and 80B... |
| 25 | [carloslfu/slotstream](https://github.com/carloslfu/slotstream) | 691 | 2026-08-28 | 2026-12-21 | search | Run a 105 GB AI model on a Mac that can't hold it. Qwen3.8-Flash-Next 4-bit, streamed from SSD on 16–64 GB Apple Silicon Macs. Fully native Swift, MLX and Metal. Offline, no... |

## AI Agents

| # | Repository | Stars | Created | Pushed | Source | Description |
| ---: | --- | ---: | :---: | :---: | :---: | --- |
| 1 | [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness) | 299,769 | 2026-08-13 | 2026-12-23 | search | DeepSeek Harness: Everything is a Plugin. |
| 2 | [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | 275,912 | 2025-07-22 | 2026-12-24 | search | The agent that grows with you |
| 3 | [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | 223,685 | 2024-04-15 | 2026-12-24 | search | Firecrawl is the knowledge infrastructure to make your agents smarter. It connects your agents to the web, and to Alexandria, our library of everything else. |
| 4 | [stablyai/orca](https://github.com/stablyai/orca) | 210,314 | 2026-03-17 | 2026-12-24 | search | Orca lets you run a fleet of bots with your own subscription (e.g. Claude Code, Grok, Agy, Codex). Available on desktop, mobile and remote runtime. |
| 5 | [Significant-Gravitas/AutoGPT](https://github.com/Significant-Gravitas/AutoGPT) | 188,712 | 2023-03-16 | 2026-12-24 | search | AutoGPT gives you a team of AI experts for research, content, sales, and operations. Use the managed platform or self-host with your own infrastructure and model access. |
| 6 | [langgenius/dify](https://github.com/langgenius/dify) | 163,660 | 2023-04-12 | 2026-12-24 | search | Build Agentic workflows, RAG pipelines, with rich AI model and tool support on one collaborative workspace. Deploy on cloud, VPC, or self-hosted, so teams move from prototype... |
| 7 | [langchain-ai/langchain](https://github.com/langchain-ai/langchain) | 151,149 | 2022-10-17 | 2026-12-24 | search | The agent engineering platform. |
| 8 | [browser-use/browser-use](https://github.com/browser-use/browser-use) | 124,267 | 2024-10-31 | 2026-12-21 | search | Stealth browser infrastructure for AI agents. 90.5% through bot walls on Stealth Bench V2, #1 of 7. |
| 9 | [paperclipai/paperclip](https://github.com/paperclipai/paperclip) | 124,119 | 2026-03-02 | 2026-12-24 | search | The open-source app everyone uses to manage agents at work |
| 10 | [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) | 124,021 | 2025-08-31 | 2026-12-24 | search | Persistent Context Across Sessions for Every Agent – Captures everything your agent does during sessions, compresses it with AI, and injects relevant context back into future... |
| 11 | [google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli) | 110,227 | 2025-04-17 | 2026-12-24 | search | An open-source AI agent that brings the power of Gemini directly into your terminal. |
| 12 | [cheaper-inference/OmniRoute](https://github.com/cheaper-inference/OmniRoute) | 96,089 | 2026-02-13 | 2026-12-24 | search | ~11.8B free tokens a month. 541 providers, 78 with free access. 311 free models. One OpenAI-compatible endpoint. Smart routing, quota-aware fallback, caching, token... |
| 13 | [infiniflow/ragflow](https://github.com/infiniflow/ragflow) | 95,858 | 2023-12-12 | 2026-12-24 | search | RAGFlow is an agent-native database: a Retrieval-Augmented Generation (RAG) engine that grew into context infrastructure. |
| 14 | [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | 90,838 | 2026-03-29 | 2026-12-24 | search | Create and edit videos with AI agents. OpenMontage is an open-source video production system that turns plain-language prompts into complete videos, from scripting and... |
| 15 | [bytedance/deer-flow](https://github.com/bytedance/deer-flow) | 86,759 | 2025-05-07 | 2026-12-24 | search | An open-source long-horizon SuperAgent harness that researches, codes, and creates. With the help of sandboxes, memories, tools, skill, subagents and message gateway, it... |
| 16 | [ruvnet/ruflo](https://github.com/ruvnet/ruflo) | 85,114 | 2025-06-02 | 2026-12-24 | search | 🌊 The original agent harness. Deploy intelligent multi-player swarms, coordinate autonomous workflows, and build conversational AI systems. Features adaptive memory,... |
| 17 | [headroomlabs-ai/headroom](https://github.com/headroomlabs-ai/headroom) | 82,539 | 2026-01-07 | 2026-12-24 | search | Compress tool outputs, logs, files, and RAG chunks before they reach the LLM. 20% fewer tokens for coding agents, 60-95% fewer tokens for JSON, same answers. Library, proxy,... |
| 18 | [hindsightai/hindsight](https://github.com/hindsightai/hindsight) | 76,217 | 2025-10-30 | 2026-12-24 | search | Hindsight: Agent Memory That Learns |
| 19 | [Mintplex-Labs/anything-llm](https://github.com/Mintplex-Labs/anything-llm) | 69,574 | 2023-06-04 | 2026-12-24 | search | Stop renting your intelligence. Own it with AnythingLLM. Everything you need for a powerful local-first agent experience |
| 20 | [LibreChat-AI/LibreChat](https://github.com/LibreChat-AI/LibreChat) | 48,564 | 2023-02-12 | 2026-12-24 | search | The open-source, self-hosted AI platform. Unified access to OpenAI, Claude, Gemini, DeepSeek, local models & more. Features Agents, Subagents, MCP, Skills, Artifacts, Code... |
| 21 | [wshobson/agents](https://github.com/wshobson/agents) | 44,086 | 2025-07-24 | 2026-12-24 | search | Plugins, agents, skills, and commands for Claude Code, Codex CLI, Cursor, OpenCode, Antigravity CLI, GitHub Copilot, and Pi, written once in Markdown and adapted to each tool... |
| 22 | [VectifyAI/PageIndex](https://github.com/VectifyAI/PageIndex) | 41,425 | 2025-04-01 | 2026-12-24 | search | 📑 PageIndex: Document Index for Vectorless, Reasoning-based RAG |
| 23 | [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp) | 41,418 | 2025-03-21 | 2026-12-23 | search | Playwright MCP server |
| 24 | [CopilotKit/CopilotKit](https://github.com/CopilotKit/CopilotKit) | 39,400 | 2023-06-19 | 2026-12-23 | search | The Frontend Stack for Agents & Generative UI. React, Angular, Mobile, Slack, and more. Makers of the AG-UI Protocol |
| 25 | [modelcontextprotocol/python-sdk](https://github.com/modelcontextprotocol/python-sdk) | 25,240 | 2024-09-24 | 2026-12-23 | local fork | The official Python SDK for Model Context Protocol servers and clients |

## Evaluation

| # | Repository | Stars | Created | Pushed | Source | Description |
| ---: | --- | ---: | :---: | :---: | :---: | --- |
| 1 | [ifixai-ai/iFixAi](https://github.com/ifixai-ai/iFixAi) | 47,353 | 2026-04-27 | 2026-12-24 | search | Independent Auditing of AI Agents. Run by human or the agent itself, to answer the most crucial question in the AI Agent Economy. Is the agent doing what is supposed to do?... |
| 2 | [langfuse/langfuse](https://github.com/langfuse/langfuse) | 39,018 | 2023-05-18 | 2026-12-24 | search | 🪢 Open source AI engineering platform: AI Gateway, agent observability, evals, and prompt/skill management, built on OpenTelemetry. One open platform for every AI call and... |
| 3 | [mlflow/mlflow](https://github.com/mlflow/mlflow) | 30,055 | 2018-06-05 | 2026-12-24 | search | The open source AI engineering platform for agents, LLMs, and ML models. MLflow enables teams of all sizes to debug, evaluate, monitor, and optimize production-quality AI... |
| 4 | [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo) | 28,814 | 2023-04-28 | 2026-12-24 | search | Test your prompts, agents, and RAGs. Red teaming/pentesting/vulnerability scanning for AI. Compare performance of GPT, Claude, Gemini, DeepSeek, and more. Simple declarative... |
| 5 | [comet-ml/opik](https://github.com/comet-ml/opik) | 23,712 | 2023-05-10 | 2026-12-24 | search | Debug, evaluate, and monitor your LLM applications, RAG systems, and agentic workflows with comprehensive tracing, automated evaluations, and production-ready dashboards. |
| 6 | [confident-ai/deepeval](https://github.com/confident-ai/deepeval) | 20,462 | 2023-08-10 | 2026-12-21 | search | The LLM Evaluation Framework |
| 7 | [EleutherAI/lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness) | 14,740 | 2020-08-28 | 2026-12-21 | local fork | A framework for few-shot evaluation of language models. |
| 8 | [NVIDIA/garak](https://github.com/NVIDIA/garak) | 12,978 | 2023-05-10 | 2026-12-22 | search | the LLM vulnerability scanner |
| 9 | [Arize-ai/phoenix](https://github.com/Arize-ai/phoenix) | 12,794 | 2022-11-09 | 2026-12-24 | search | AI Observability & Evaluation |
| 10 | [Tencent/AI-Infra-Guard](https://github.com/Tencent/AI-Infra-Guard) | 8,063 | 2024-12-25 | 2026-12-11 | search | A full-stack AI Red Teaming platform securing AI ecosystems via Agent Scan, Skills Scan, MCP scan, AI Infra scan and LLM jailbreak evaluation. |
| 11 | [open-compass/opencompass](https://github.com/open-compass/opencompass) | 7,718 | 2023-06-15 | 2026-12-23 | search | OpenCompass is an LLM evaluation platform, supporting a wide range of models from OpenAI, Anthropic, Gemini, Qwen, GLM, DeepSeek, etc, across 100+ datasets covering knowledge,... |
| 12 | [jeinlee1991/chinese-llm-benchmark](https://github.com/jeinlee1991/chinese-llm-benchmark) | 6,553 | 2023-06-04 | 2026-12-15 | search | 非线智能 NoneLinear - ReLE评测：中文AI大模型能力评测（持续更新）：目前已囊括374个大模型，覆盖chatgpt、gpt-5.4、谷歌gemini-3.1-pro、Claude-4.6、文心ERNIE-X1.1、ERNIE-5.0、qwen3.6-max、qwen3.6-plus、百川、讯飞星火、商汤senseChat等商用模型，... |
| 13 | [Helicone/helicone](https://github.com/Helicone/helicone) | 6,330 | 2023-01-31 | 2026-12-20 | search | 🧊 Open source LLM observability platform. One line of code to monitor, evaluate, and experiment. YC W23 🍓 |
| 14 | [Giskard-AI/giskard-oss](https://github.com/Giskard-AI/giskard-oss) | 6,027 | 2022-03-06 | 2026-12-24 | search | 🐢 Open-Source Evaluation & Testing library for LLM Agents |
| 15 | [EvolvingLMMs-Lab/lmms-eval](https://github.com/EvolvingLMMs-Lab/lmms-eval) | 4,539 | 2024-03-07 | 2026-12-16 | search | One-for-All Multimodal Evaluation Toolkit Across Text, Image, Video, and Audio Tasks |
| 16 | [future-agi/future-agi](https://github.com/future-agi/future-agi) | 4,532 | 2026-04-23 | 2026-12-24 | search | Open-source, end-to-end platform for evaluating, observing, and improving LLM and AI agent applications. Tracing · Evals · Simulations · Datasets · Gateway · Guardrails.... |
| 17 | [truera/trulens](https://github.com/truera/trulens) | 3,734 | 2020-11-02 | 2026-12-24 | search | Evaluation and Tracking for LLM Experiments and AI Agents |
| 18 | [lmnr-ai/lmnr](https://github.com/lmnr-ai/lmnr) | 3,589 | 2024-08-29 | 2026-12-24 | search | Laminar - open-source observability platform purpose-built for AI agents. YC S24. |
| 19 | [openlit/openlit](https://github.com/openlit/openlit) | 3,181 | 2024-01-23 | 2026-12-24 | search | Open-source intelligence layer for AI ROI: OpenTelemetry-native AI agent & LLM observability with evals, guardrails, prompt management, cost & GPU monitoring. Self-host free. |
| 20 | [msoedov/agentic_security](https://github.com/msoedov/agentic_security) | 2,097 | 2024-04-11 | 2026-12-24 | search | Agentic LLM Vulnerability Scanner / AI red teaming kit 🧪 |
| 21 | [0sec-labs/0security](https://github.com/0sec-labs/0security) | 2,050 | 2026-08-19 | 2026-12-24 | search | The open-source framework to test, improve and secure code, AI applications and agents. |
| 22 | [NVIDIA-NeMo/Gym](https://github.com/NVIDIA-NeMo/Gym) | 1,450 | 2025-08-25 | 2026-12-24 | search | Evaluate and improve AI agents: run agents on tasks, score every attempt, and use the results to optimize the agent or train the model |
| 23 | [claw-eval/claw-eval](https://github.com/claw-eval/claw-eval) | 978 | 2026-03-11 | 2026-12-24 | search | Claw-Eval is an evaluation harness for evaluating LLM as agents. All tasks verified by humans. |
| 24 | [responsibleai/ASSERT](https://github.com/responsibleai/ASSERT) | 384 | 2026-04-30 | 2026-12-24 | search | Requirement-driven evaluation harness for AI agents and LLM applications. Generate behavior-specific test cases, run them against any target (hosted models, callable wrappers,... |
| 25 | [OpenBMB/UltraEval-Audio](https://github.com/OpenBMB/UltraEval-Audio) | 335 | 2024-11-11 | 2026-12-24 | search | Your faithful, impartial partner for audio evaluation — know yourself, know your rivals. 真实评测，知己知彼。A unified benchmark framework for ASR/TTS/Audio Codec/audio LLM evaluation |
