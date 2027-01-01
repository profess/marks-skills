# marks-skills

My skills for Claude Code and Codex.

## Install all skills

Copy this and paste it into Claude Code, Codex or another coding agent:

```
Install all skills from the private GitHub repo profess/marks-skills for me.

1. Check that `gh auth status` works. If not, stop and ask me to run `gh auth login`.
2. If ~/marks-skills doesn't exist, run `gh repo clone profess/marks-skills ~/marks-skills`.
   If it does, run `git -C ~/marks-skills pull --ff-only`.
3. Run `~/marks-skills/sync.sh install`. It copies the skills to ~/.claude/skills and ~/.codex/skills.
4. If it says that some skills differ, show me which ones and what differs. Use
   `~/marks-skills/sync.sh install --force` only after I say yes, because it overwrites them.
5. Tell me which skills are installed, and that I need to open a new session to use them.
```

Or do it yourself in a terminal:

```
gh repo clone profess/marks-skills ~/marks-skills && ~/marks-skills/sync.sh install
```

Then open a new session. The skills go into `~/.claude/skills` and `~/.codex/skills`.

The repo is private, so this needs the [GitHub CLI](https://cli.github.com), logged in with
`gh auth login` to an account that can see it.

To get the newest version later:

```
git -C ~/marks-skills pull && ~/marks-skills/sync.sh install --force
```

`--force` overwrites skills that differ from the repo. Save your own changes first, as below.

## Save changes

After changing or adding a skill, in the folder of this repo:

```
./sync.sh save
git add -A && git commit -m "Update skills" && git push
```

`install` stops before it overwrites a skill that differs from the repo.
To delete a skill, delete it on the computer and in the repo.

## Folders

- `shared/`: the same for both apps
- `claude/`: only for Claude Code, or its own version
- `codex/`: only for Codex, or its own version

`sync.sh save` sorts the skills into these.

## Skills

**Plan and design**
- `design-discussion`: talk a feature through before any code
- `grill-me`: a tough interview about a plan
- `write-spec`: turn the design into a spec
- `goldfish-test`: can someone without context build it from the spec?
- `context-hierarchy`: nested `CLAUDE.md` or `AGENTS.md` files

**Understand and review**
- `uml-visualizer`: a UML-style diagram of any change
- `change-walkthrough`: a guided tour of a finished change
- `code-critique`, `mean-review`: critical reviews
- `unit-test-audit`: which tests are worth keeping

**Write**
- `comment-skill`: comments and docs in code
- `springboot-style-guide`: Spring Boot conventions
- `karpathy-guidelines`: avoid common AI coding mistakes
- `deslop-questions`: clean up exam questions

**Reply style**
- `i-have-adhd`: answers shaped for ADHD
- `caveman`: very short answers

## Made by others

- `i-have-adhd`: Ayoub Ghriss, MIT, license in its folder
- `karpathy-guidelines`: marked MIT; based on Andrej Karpathy's remarks
- `caveman`: author and license not recorded in its file

Sort out the last two before making this repo public.
