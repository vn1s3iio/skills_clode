@echo off
setlocal DisableDelayedExpansion
git -C "%~dp0." -c "alias.sync-setup=!bash .agents/skills/sync-folders/tools/sync.sh setup" sync-setup
