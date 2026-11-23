# Example: a small reference-style skill

Read this to see what a complete small skill looks like. This one gives the agent facts it can't infer, which is the most common good reason for a skill.

It's adapted from a published custom-skills example. Two things were changed to fit the Agent Skills spec:
- The name is in spec format, rather than the human-friendly "Brand Guidelines".
- The metadata is YAML frontmatter, rather than a "## Metadata" heading.

The file below would be saved as `brand-guidelines/SKILL.md`.

```markdown
---
name: brand-guidelines
description: Applies Acme Corp's brand guidelines (official colours, fonts, sizes and logo rules) to presentations, documents and marketing materials. Use when creating or reviewing external-facing material for Acme Corp. Not for internal notes or code.
---

# Brand guidelines

Apply these standards to every external-facing document or presentation for Acme Corp, so all output matches Acme's visual identity.

## Colours
- Primary: #FF6B35 (Coral)
- Secondary: #004E89 (Navy Blue)
- Accent: #F7B801 (Gold)
- Neutral: #2E2E2E (Charcoal)

## Typography
- Headers: Montserrat Bold
- Body text: Open Sans Regular
- Sizes: H1 32pt, H2 24pt, body 11pt

## Logo
- Use the full-colour logo on light backgrounds and the white logo on dark backgrounds.
- Keep at least 0.5 inches of clear space around the logo.

## When to apply
PowerPoint presentations, Word documents shared externally, marketing materials, and client reports.

## Resources
When you need the logo files or font downloads, use the files in assets/.
```

## Why it works

- **Every line is something the model couldn't guess:** hex values, font names, point sizes, spacing. A checker could verify each one.
- **The description** says what the skill does and when to use it, and ends with a "Not for" sentence.
- **It covers one job,** and it's short enough to load whole.
