# marks-skills

My skills and agents for Claude Code and Codex.

## Install all skills

Copy this and paste it into Claude Code, Codex or another coding agent:

```
Install all skills and agents from https://github.com/profess/marks-skills for me.

1. If ~/marks-skills doesn't exist, run
   `git clone https://github.com/profess/marks-skills.git ~/marks-skills`.
   If it does, run `git -C ~/marks-skills pull --ff-only`.
2. Run `~/marks-skills/sync.sh install`. It copies them to the folders
   skills/ and agents/ in ~/.claude and ~/.codex.
3. If it says that some differ, show me which ones and what differs. Use
   `~/marks-skills/sync.sh install --force` only after I say yes, because it overwrites them.
4. Tell me which skills and agents are installed, and that I need to open a new session to use them.
```

Or do it yourself in a terminal:

```
git clone https://github.com/profess/marks-skills.git ~/marks-skills && ~/marks-skills/sync.sh install
```

Then open a new session. Everything goes into the folders `skills` and `agents` in
`~/.claude` and `~/.codex`.

To get the newest version later:

```
git -C ~/marks-skills pull && ~/marks-skills/sync.sh install --force
```

`--force` overwrites what differs from the repo. Save your own changes first, as below.

## Save changes

After changing or adding a skill or agent, in the folder of this repo:

```
./sync.sh save
git add -A && git commit -m "Update skills" && git push
```

`install` stops before it overwrites something that differs from the repo.
To delete a skill or agent, delete it on the computer and in the repo.

## Folders

- `shared/`: the same for both apps
- `claude/`: only for Claude Code, or its own version
- `codex/`: only for Codex, or its own version
- `agents/`: the agents, in a folder for each app

`sync.sh save` sorts everything into these.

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

## Agents

Read-only helpers that review with fresh eyes. Ask for one by name.

- `code-critic`: reviews code or a plan, using the skill `code-critique`
- `unit-test-auditor`: finds weak or needless tests, using the skill `unit-test-audit`

## Made by others

- `i-have-adhd`: Ayoub Ghriss, MIT, license in its folder
- `caveman`: Julius Brussee, from [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman)
  (version of 2026-08-23), MIT, license in its folder
- `karpathy-guidelines`: from
  [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills), marked MIT
  there; based on Andrej Karpathy's remarks

## License

[MIT](LICENSE) for everything except the skills listed under "Made by others", which keep their own
licenses.
