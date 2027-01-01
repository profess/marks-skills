# marks-skills

My skills for Claude Code and Codex.

## Use

On a new computer:

```
gh repo clone marks-skills
cd marks-skills
./sync.sh install
```

After changing or adding a skill on a computer:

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
