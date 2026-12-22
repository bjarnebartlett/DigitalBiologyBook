# Claude Code setup for this book

Claude Code reads this folder in every session. Type a skill's name with a
slash (`/edit-start 09`), or ask in plain words and Claude picks the skill.
`CLAUDE.md` holds the rules; a skill holds the steps for one job.

| Skill | Use it to |
|---|---|
| `/edit-start NN` | open your editing pass on a chapter |
| `/edit-done NN` | close the pass, log what your edits teach, check the chapter |
| `/apply-edit-rules NN` | apply the rules learned from your edits to other chapters |
| `/review-chapter NN` | review a chapter as its reader would, into `reviews/` |
| `/apply-review NN` | apply the findings you accepted |
| `/clarity-pass NN` | fix sentences that a reader must read twice |
| `/listing-design NN` | propose better listings, without editing |
| `/figures` | draw or change a figure |
| `/rename-chapter` | renumber, rename, split or merge chapters |
| `/capture` | save what a session learned |

`settings.json` runs two hooks. One tells a new session which editing passes
are open (`hooks/open_passes.sh`, read-only). The other shows a reminder to
run `/capture` before Claude Code compacts a long conversation.

## Where these came from

The workflow follows the one Bruce Eckel built for *Thinking in Python*
(<https://github.com/BruceEckel/ThinkingInPython>, `.claude/`). His repository
is licensed CC BY-NC-ND 4.0, which doesn't allow sharing changed versions, so
these files are written from scratch for this book and copy none of his text.
Don't paste his skill files in here without his permission.
