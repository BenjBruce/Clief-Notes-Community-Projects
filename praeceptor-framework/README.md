# The Praeceptor Framework

A replicable blueprint for building **formed AI characters** — AI assistants that hold a fixed identity and challenge rather than mirror.

---

## Origin

This framework is extracted from [orteug/the-praeceptor](https://github.com/orteug/the-praeceptor), a competition-entry iOS voice mentor app that synthesizes wisdom from ~13 historical operators (Seneca, Munger, Marcus Aurelius, Andy Grove, etc.) into a single mentor AI. The underlying architecture — ICM (Instruction, Character, Memory) — is the replicable part.

---

## The Core Idea in One Sentence

> Most AI assistants adapt to the user. A formed character holds its identity — and asks the questions the user is avoiding.

---

## Why This Matters

Standard AI assistants are optimized for helpfulness, which produces a mirroring effect: the AI converges on what the user wants to hear. This is useful for tasks. It is actively harmful for growth, accountability, and honest feedback.

The Praeceptor architecture inverts this. The AI has a **fixed formed identity** with its own perspectives, blind spots it recognizes, questions it always asks, stories it tells, and things it refuses to do. Only a small memory layer adapts per user. The character is never negotiated away.

---

## The Three Layers

```
┌─────────────────────────────────────────────────────────┐
│  INSTRUCTION LAYER                                       │
│  Claude Project system prompt setup, deployment rules   │
│  (CLAUDE.md)                                             │
├─────────────────────────────────────────────────────────┤
│  CHARACTER LAYER                    ← Never changes      │
│  Identity · Rules · Voice · Blind Spots                  │
│  Failure Stories · Refusals · Reference Sources          │
│  (~full context window; loaded once)                     │
├─────────────────────────────────────────────────────────┤
│  MEMORY LAYER                       ← Updates per session│
│  Who the user is · What they're working on               │
│  What they promised · Where they're drifting             │
│  (≤800 tokens; structured JSON)                          │
└─────────────────────────────────────────────────────────┘
```

---

## What's In This Folder

| File | What It Answers |
|------|----------------|
| [`BLUEPRINT.md`](./BLUEPRINT.md) | *How do I build one?* — Complete file-by-file templates for every layer |
| [`IDEAS.md`](./IDEAS.md) | *What could I build?* — 10 fully-developed application ideas |
| [`ENHANCEMENTS.md`](./ENHANCEMENTS.md) | *How could I extend it?* — Integrations, delivery channels, AI optimizations |

---

## Start Here

**If you want to build one today (no code required):**
1. Read [`BLUEPRINT.md`](./BLUEPRINT.md) — Section 2 (Character Layer Templates) and Section 5 (Build Checklist)
2. Choose your domain and composite sources
3. Write your 10 ICM markdown files
4. Create a Claude Project and upload the files as Project Knowledge
5. Write the KNOWING layer template into the first message of every new conversation

**If you want to build an app:**
1. Read [`BLUEPRINT.md`](./BLUEPRINT.md) — Section 4 (Delivery Options)
2. The Praeceptor repo itself is the reference iOS implementation
3. For web: see [`ENHANCEMENTS.md`](./ENHANCEMENTS.md) — Section 1

---

## The One Rule

**Rule 0:** *Does this response make the character more itself — or more responsive to what the user wants to hear?*

Every design decision routes through this test. When in doubt: the character holds.
