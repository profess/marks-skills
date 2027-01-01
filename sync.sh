#!/bin/bash
# Copies skills and agents between this repo and the folders where Claude Code and Codex look for them.
set -euo pipefail

repo=$(cd "$(dirname "$0")" && pwd)
claude="$HOME/.claude/skills"
codex="$HOME/.codex/skills"
claude_agents="$HOME/.claude/agents"
codex_agents="$HOME/.codex/agents"

usage() {
  echo "usage: ./sync.sh save               computer -> repo"
  echo "       ./sync.sh install [--force]  repo -> computer"
  exit 2
}

same() { diff -rq -x .DS_Store -x __pycache__ "$1" "$2" > /dev/null; }

copy() {
  mkdir -p "$(dirname "$2")"
  rm -rf "$2"
  cp -R "$1" "$2"
}

# A skill is a folder with a SKILL.md. That leaves out the folders the apps manage themselves.
names() {
  local file
  for file in "$1"/*/SKILL.md; do
    if [ -f "$file" ]; then basename "$(dirname "$file")"; fi
  done
}

# An agent is one file: .md for Claude Code, .toml for Codex. Calls "$1 <file> <same file in $3>".
each_agent() {
  local file
  for file in "$2"/*.md "$2"/*.toml; do
    if [ -f "$file" ]; then "$1" "$file" "$3/$(basename "$file")"; fi
  done
}

# The same for both apps: shared/. Otherwise each app's version goes in its own folder.
save() {
  local name
  for name in $({ names "$claude"; names "$codex"; } | sort -u); do
    rm -rf "$repo/shared/$name" "$repo/claude/$name" "$repo/codex/$name"
    if [ -d "$claude/$name" ] && [ -d "$codex/$name" ] && same "$claude/$name" "$codex/$name"; then
      copy "$claude/$name" "$repo/shared/$name"
    else
      if [ -d "$claude/$name" ]; then copy "$claude/$name" "$repo/claude/$name"; fi
      if [ -d "$codex/$name" ]; then copy "$codex/$name" "$repo/codex/$name"; fi
    fi
  done
  each_agent copy "$claude_agents" "$repo/agents/claude"
  each_agent copy "$codex_agents" "$repo/agents/codex"
  git -C "$repo" status --short
  echo "Saved. Look at the changes, then commit and push."
}

# Calls "$1 <place in the repo> <place on the computer>" for every skill and agent.
each() {
  local name
  for name in $(names "$repo/shared"); do
    "$1" "$repo/shared/$name" "$claude/$name"
    "$1" "$repo/shared/$name" "$codex/$name"
  done
  for name in $(names "$repo/claude"); do "$1" "$repo/claude/$name" "$claude/$name"; done
  for name in $(names "$repo/codex"); do "$1" "$repo/codex/$name" "$codex/$name"; done
  each_agent "$1" "$repo/agents/claude" "$claude_agents"
  each_agent "$1" "$repo/agents/codex" "$codex_agents"
}

list_different() {
  if [ -e "$2" ] && ! same "$1" "$2"; then echo "  $2"; fi
}

install() {
  local different
  different=$(each list_different)
  if [ -n "$different" ] && [ "${1:-}" != "--force" ]; then
    echo "Nothing was installed. These differ from the repo and would be overwritten:"
    echo "$different"
    echo "Keep them with ./sync.sh save, or overwrite them with ./sync.sh install --force"
    exit 1
  fi
  each copy
  echo "Installed. Open a new session to use them."
}

case "${1:-}" in
  save) save ;;
  install) install "${2:-}" ;;
  *) usage ;;
esac
