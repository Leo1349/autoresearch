# Git Split Plan 2026-05-06

Generated from `git -c core.quotepath=false status --porcelain=v1` after the final release-manifest update.

## Counts

- Research code / paper / experiment artifacts: 239
- Repository governance / README / skills / templates / tools: 70
- Other / needs manual decision: 0

## Suggested Non-Interactive Staging

```powershell
git add --pathspec-from-file=research/local_validation/2026-05-06_release_validation/git_release_research_paths.txt
git add --pathspec-from-file=research/local_validation/2026-05-06_release_validation/git_repo_governance_paths.txt
```

Use the commands separately and inspect each staged diff before committing. No files were reverted or committed during this cleanup pass.
