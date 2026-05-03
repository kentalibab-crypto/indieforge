---
name: brand-voice-per-client
description: Maintain different communication voices per client memory — tone, jargon, language, formality, emoji usage, message length preferences. Pairs with multi-client-tg-dashboard for context-aware reply drafting. Use whenever drafting, sending, or summarizing client-facing content.
when_to_use: Before any client message goes out (TG, email, GitHub PR comment, invoice cover note). Especially when switching between clients during a single session — voice drift is the silent reputation killer.
---

# Brand Voice Per Client

The freelancer who writes the same way to every client sounds like a SaaS auto-responder. The freelancer with calibrated voice per client sounds like a partner.

This skill stores per-client voice profiles and applies them automatically to every drafted message.

## Voice profile schema

`data/voices/<client-slug>.yaml`:

```yaml
client: Denis Milko
project: 1Legion
language: uk
formality: high
brevity: high
emoji_usage: never
greeting_style: "Добрий день, [Name]"
sign_off: "—"
preferred_message_length: under_200_words
forbidden_phrases:
  - "I think maybe"
  - "no problem!"
  - "easy peasy"
preferred_phrases:
  - "Перевірила. Все працює."
  - "Деплой verified."
  - "Скажіть якщо ще щось треба."
technical_depth: high
explain_jargon: false
preferred_format:
  - bulleted_lists_for_status
  - inline_screenshots
  - URL_with_cb_param
```

## Auto-extraction from chat history

First-run: skill reads last 50 messages with each client and proposes a voice profile. You review and approve.

```bash
$ python scripts/extract_voice.py --client "Denis Milko"

Analyzing 50 most recent messages with @DevinITLab...

Detected voice profile:
- Language: Ukrainian (95% of messages)
- Formality: high (uses "Ви" forms, no slang)
- Brevity: high (avg message 47 words)
- Emoji: never (0 emoji in 50 messages)
- Technical depth: very high (assumes WP/CSS/PHP context)
- Sign-off: rare, mostly bare statements

Proposed profile saved to data/voices/denis-milko.yaml. Edit as needed.
```

## How it integrates

### With `multi-client-tg-dashboard`
When you click "draft reply" on a Denis message, the dashboard loads `denis-milko.yaml` and prompts Claude:

> "Generate a reply in Ukrainian, formal, under 200 words, no emoji, technical, no greeting flourish, no sign-off. Use 'Перевірила' style for status updates. Forbidden phrases: [...]. Context: [Denis's last message]. Action needed: [what user wants to convey]."

### With `invoice-generator`
Cover messages auto-generated in client's voice. Olexandr gets a warm Ukrainian cover, Ace gets concise English, Pavel gets professional Russian.

### With `client-brief-parser`
When parsing a brief, the skill checks if a voice profile exists for that client and notes any voice signals from the brief itself (formal vs casual, language preference) for future use.

## Common voice patterns by client type

The skill ships with starter profiles you can clone:

- `templates/voice-east-european-formal-uk.yaml` — Ukrainian formal, technical, no emoji
- `templates/voice-east-european-formal-ru.yaml` — same but Russian
- `templates/voice-us-startup-casual-en.yaml` — English casual, async, GitHub-style
- `templates/voice-uk-corporate-en.yaml` — British formal English
- `templates/voice-de-technical-en.yaml` — German clients, English, very precise
- `templates/voice-pl-direct-en.yaml` — Polish clients, English, direct
- `templates/voice-eu-creative-agency-en.yaml` — agency clients, warm professional

## Voice drift detection

The skill periodically samples your sent messages and flags drift:

```
[Voice drift alert]
Last 5 messages to Denis Milko deviated from profile:
- 3 messages used emoji (profile: never)
- 1 message included "easy peasy" (forbidden)
- Avg length jumped to 380 words (profile: under 200)

Update profile or correct in next message?
```

This catches the "I started using emoji because I'd been writing to Ace all morning" problem before clients notice.

## Privacy

Voice profiles are local. The Claude API call when drafting only sends:
- Voice profile (no PII)
- Conversation context (just the chat history relevant to current draft)
- Drafting instruction

Nothing gets stored on Anthropic side beyond standard 30-day retention.

## How Claude should use this

Before drafting any client message, read `data/voices/<client-slug>.yaml`. If missing, prompt to extract or create. Apply ALL constraints in the profile to the draft. If user pushes back ("make it warmer"), don't override the profile — ask if profile should be updated.

## Real-world impact

For the founder running 6 clients with very different voices (UA-formal Denis, UA-warm Olexandr, EN-casual Ace, EN-corporate Pavel...): zero "wrong voice" incidents in 4+ months since adoption. Compare to: 2-3 awkward voice-mismatch moments per month before.

Compounds with retention — clients comment on "you really get how I communicate."

## License

Paid pack — single-user commercial license. Lifetime updates.
