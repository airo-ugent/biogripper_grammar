#!/usr/bin/env bash
# Documentation of the Qwen server on Mammoet as observed on 2026-10-14 13:20-13:30 CEST
# (plan Task 4, Step 5). NOT a script anyone runs: Qwen is started and stopped by humans
# only (D8). It exits before doing anything. Decision file: docs/decisions/2026-10-14-qwen-serving.md.
echo "documentation only: Qwen is started and stopped by humans (D8); see the comments in $0" >&2
exit 1

# --- Observed (ps, read only) -------------------------------------------------------------
# Owner: user louadria, started Wed 2026-10-14 10:22:32, in Docker, both GPUs, host port 8084.
#
# docker run --name qwen4-flashnext --gpus "device=0,1" --ipc=host --cap-add=SYS_PTRACE \
#   -v <louadria>/.hermes/profiles/qwen38/home/.cache:/cache:ro \
#   -v <louadria>/qwen38-flashnext/qwen38-flash-next-2x-rtx6000-sm120/patches/ple_layer.patched.py:\
#      /usr/local/lib/python3.12/dist-packages/vllm/models/qwen3_8_flash_next/nvidia/ple_layer.py:ro \
#   -v <louadria>/.mammoet-dashboard:/root/.mammoet-dashboard -v <louadria>/.mammoet-dashboard:/opt/mammoet-py:ro \
#   -e HF_HOME=/cache/huggingface -e PYTHONPATH=/opt/mammoet-py -e VLLM_PLE_CPU_OFFLOAD=1 -e VLLM_PLE_FORCE_FP8=1 \
#   -e VLLM_USE_DEEP_GEMM=0 -e VLLM_MOE_USE_DEEP_GEMM=0 -e PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True \
#   -e VLLM_ALLOW_LONG_MAX_MODEL_LEN=1 -e CUDA_DEVICE_ORDER=PCI_BUS_ID \
#   -p 8084:8000 vllm/vllm-openai:qwen38-flash-next -- \
# vllm serve --model RadixArk/Qwen3.8-Flash-Next-NVFP4 --quantization modelopt \
#   --served-model-name qwen3.8-flash-next \
#   --tensor-parallel-size 2 --enable-expert-parallel --disable-custom-all-reduce \
#   --gpu-memory-utilization 0.9 --max-model-len 1010000 --max-num-seqs 32 --max-num-batched-tokens 4096 \
#   --hf-overrides '{"text_config": {"rope_parameters": {"mrope_interleaved": true, "mrope_section": [11, 11, 10],
#                    "rope_type": "yarn", "rope_theta": 10000000, "partial_rotary_factor": 0.25, "factor": 4.0,
#                    "original_max_position_embeddings": 262144}}}' \
#   --reasoning-parser qwen3 --tool-call-parser qwen3_coder --enable-auto-tool-choice \
#   --trust-remote-code --enable-prompt-tokens-details \
#   --middleware mammoet_tracker.middleware \
#   --compilation-config '{"mode":"NONE","cudagraph_mode":"FULL_DECODE_ONLY",
#                          "cudagraph_capture_sizes":[4,8,12,16,20,24,28,32],
#                          "inductor_compile_config":{"triton.autotune_at_compile_time":false}}' \
#   --speculative-config '{"method":"qwen3_8_flash_next_mtp","num_speculative_tokens":3}' \
#   --host 0.0.0.0 --port 8000
#
# GET /version  -> {"version":"0.1.dev20073+g8e685d198"} (a dev build in a custom image)
# GET /v1/models (with the key) -> qwen3.8-flash-next, root RadixArk/Qwen3.8-Flash-Next-NVFP4,
#   max_model_len 1010000. Without the key: 401 (no --api-key on the command line; the auth
#   comes from the image or the middleware). qwen3.8-27b: 404 "does not exist" (D12 normal state).
#
# --- Compared with the 2026-10-05 proposal ------------------------------------------------
# proposal: vllm serve "<model>" --tensor-parallel-size 2 --max-model-len 131072
#           --reasoning-parser qwen3 --enable-auto-tool-choice --tool-call-parser qwen3_coder
# tensor-parallel-size 2 ............ same
# reasoning-parser qwen3 ............ same
# enable-auto-tool-choice ........... same (tool calling works, tests/test_qwen_api.py)
# tool-call-parser qwen3_coder ...... same
# max-model-len ..................... 1010000 instead of 131072 (larger; no change needed)
# max-num-seqs 32 ................... extra; caps concurrency at 32 streams per server
# speculative MTP (3 tokens) ........ extra; speeds decode, throughput depends on content
# guided decoding ................... `guided_json` in extra_body is ignored by this build;
#                                     use extra_body={"structured_outputs": {"json": schema}}
#                                     or response_format json_schema (client side, no flag change)
#
# --- Client side --------------------------------------------------------------------------
# QWEN_BASE_URL=http://localhost:8084/v1, QWEN_API_KEY and QWEN_MODELS in ~/.config/biogripper/env
# (chmod 600, outside the repo; template scripts/env.example).
