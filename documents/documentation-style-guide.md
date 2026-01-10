# Documentation Style Guide

## Purpose

This style guide ensures consistency, clarity, and usability across all Duskbourne Divine documentation. Following these standards improves readability and maintainability.

## File Naming Conventions

- Use lowercase with hyphens: `file-name.md`
- Descriptive names: `agent-behavior.md` not `agents.md`
- Consistent extensions: `.md` for all documentation

## Structure and Formatting

### Headers

- Use `#` for main title
- Use `##` for major sections
- Use `###` for subsections
- Use `####` for sub-subsections
- Keep header hierarchy logical (don't skip levels)

### Lists

- Use `-` for unordered lists
- Use `1.` for ordered lists
- Consistent indentation (2 spaces)
- Keep list items concise

### Code Blocks

- Use triple backticks with language: ```rust
- Use inline `code` for technical terms
- Include syntax highlighting where possible

### Links and References

- Use relative paths: `../02-technical/architecture.md`
- Descriptive link text: `[Agent System Overview](../04-agents/agent_system_overview.md)`
- Cross-reference related documents

### Tables

- Use Markdown table syntax
- Align columns consistently
- Include headers for all tables

## Content Standards

### Tone and Voice

- Technical but accessible
- Active voice preferred
- Clear, concise language
- Avoid jargon without explanation

### Terminology

- Consistent technical terms (see [Glossary](glossary.md))
- Define acronyms on first use
- Use approved project terminology

### Examples and Code

- Include practical examples
- Comment code snippets
- Show both "good" and "bad" examples where relevant

## Visual Elements

- Use diagrams for complex systems
- Include flowcharts for processes
- Add images with alt text
- Mermaid diagrams for technical flows (use .mmd extension for source files)
- Consider both .md and .mmd formats for diagrams to ensure accessibility

## Maintenance

- Update this guide as standards evolve
- Review documents quarterly for compliance
- Document exceptions with justification

## Tools and Validation

- Use markdown linters (e.g., markdownlint)
- Preview rendered output
- Check links regularly
- Validate cross-references

### CI Integration

- Set up automated markdown linting in CI pipelines
- Use tools like `markdown-link-check` for link validation
- Run checks on pull requests to maintain quality
- Consider GitHub Actions for workflow automation

## Examples

### Good Header Structure

```
# Main Title

## Major Section

### Subsection

#### Sub-subsection
```

### Good Cross-References

See [World Generation](../03-world/world.md) for tectonic details.

### Good Table Format

| Component | Description             | Status        |
|-----------|-------------------------|---------------|
| ECS       | Entity Component System | ✅ Implemented |

### Good Code Example

```rust
// Calculate agent health
fn calculate_health(stats: &AgentStats) -> f32 {
    stats.vitality * stats.stamina * 0.1
}
