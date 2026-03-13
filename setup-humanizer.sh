#!/bin/bash
# Install the humanizer skill for Claude Code
set -e

mkdir -p ~/.claude/skills

if [ -d ~/.claude/skills/humanizer ]; then
  echo "Updating humanizer skill..."
  git -C ~/.claude/skills/humanizer pull
else
  echo "Installing humanizer skill..."
  git clone https://github.com/blader/humanizer.git ~/.claude/skills/humanizer
fi

echo "Done. Use /humanizer in Claude Code to invoke the skill."
