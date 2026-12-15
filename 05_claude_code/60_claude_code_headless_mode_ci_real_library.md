# Lesson 60: Claude Code headless mode & CI - the real tool / config

```
# Shell: one-shot, scriptable runs
claude -p "Summarize the failing tests" \
  --output-format json \
  --allowedTools "Read,Grep,Bash(pytest:*)" \
  --max-turns 3

git diff main | claude -p "Review this diff for bugs"      # pipe input in

# File: .github/workflows/claude-review.yml
name: Claude review
on: pull_request
permissions:
  contents: read
  pull-requests: write
jobs:
  review:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: anthropics/claude-code-action@v1
        with:
          anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}
          prompt: "Review this PR for bugs and missing tests"
          claude_args: "--max-turns 5"
```
