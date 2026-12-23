# Context engineering — local model configuration

Date: 23 December 2026

## Problem

The first OpenCode architectural review failed because
the prompt exceeded the available context window.

## Evidence

Original model: qwen3.5:4b-q8_0
Active context: 4096 tokens
Memory consumption: 5.0 GB

## Corrective action

Created a dedicated Ollama configuration using the
existing Qwen 3.5 4B Q8 model.

FROM qwen3.5:4b-q8_0
PARAMETER num_ctx 32768

## Verification

Model: tribunal-qwen:32k
Active context: 32768 tokens
Memory consumption: 5.9 GB
Processor: 100% GPU

Verified using ollama ps and ollama show.

## Lesson

An advertised context window does not guarantee that
the running model has that context available.

Inspect runtime configuration and supply only the
context needed for each development task.

OpenCode retry remains pending.
