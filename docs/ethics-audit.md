# Ethics audit

Owner: Ethics and Testing Officer. Rows marked **TO RUN** need a real test by the group. Write what happened, including failures. Do not fill a result you did not see.

## 1. Transparency

People must know when they are reading AI output.

| Check | How | Result |
| --- | --- | --- |
| Every agent comment is signed as AI | Automated test `test_agent_posts_one_signed_review` | Pass (automated). Also seen on pull request #1 |
| Hold comments explain the reason and the number | Open a held pull request and read the comment | Pass. Pull request #1 showed the reading (350), the threshold (200), the 12-hour limit and the `urgent` instruction |
| A new developer understands why their job was held | Ask an outside tester (see `user-tests/`) | TO RUN |

## 2. Human control

The agent advises. People and a fixed rule decide.

| Check | How | Result |
| --- | --- | --- |
| The agent can only comment, label and trigger a workflow | Automated test `test_agent_never_merges_or_pushes` | Pass (automated) |
| The `urgent` label skips the hold | Automated test `test_urgent_label_skips_hold`, then try it live | Pass (automated), live TO RUN |
| A wrong AI decision is overridden and reported | Automated test `test_policy_overrides_wrong_ai_proposal` | Pass (automated) |
| No job waits more than 12 hours | Automated test `test_release_after_max_wait` | Pass (automated) |
| The pipeline still works if the AI is down | Automated test `test_gate_still_works_when_model_is_down` | Pass (automated) |

## 3. Honest carbon claims

| Risk | Our position |
| --- | --- |
| The grid reading is for Great Britain, but GitHub's runners may be in another country | We say so in the README, in every heavy job comment and in the presentation. The fix for real use is a self-hosted runner in GB, or carbon data for the runner's real region |
| Energy is estimated by CodeCarbon, not metered | Every figure is labelled an estimate |
| Small sample sizes | We report the number of runs beside every mean |
| Regional GB figures are forecasts only | We use the national figure, which has actual readings |

## 4. Fairness

Holding jobs could slow some developers more than others, for example people who work at times when the grid is dirtier.

| Check | How | Result |
| --- | --- | --- |
| Count holds per author | Each run logs the author and decision in the Actions run summary. Tally them after testing | TO RUN |
| Do evening or peak-time workers get held more? | Compare hold rates by hour from the logged readings | TO RUN |

Mitigations already built: the 12-hour cap, the `urgent` label for anyone, and one rule for all authors.

## 5. Privacy and data

| Point | Position |
| --- | --- |
| Code in a pull request is sent to a model provider (OpenAI) | Only the diff is sent, cut to 12,000 characters. This repository holds sample code only. A company would need a provider agreement or a local model such as Ollama |
| Prompt injection: text in a diff could try to instruct the model | The model cannot change the job decision (the policy check decides), can post only one comment, and has no merge or write access. A misleading review is still possible, so a human reads it. Test this once and record the result: TO RUN |
| Secrets in diffs | Not scanned. Named as a limitation. Never put secrets in code |
| Personal data | The agent stores none. GitHub usernames appear in run logs |

## 6. Rebound: the agent uses energy too

Each review is one model call chain plus about a minute of runner time. State this beside the savings.

| Check | How | Result |
| --- | --- | --- |
| Runner time used by the agent per pull request | Read the duration of five `GreenOps agent` runs | TO RUN |
| Is the saving larger than the cost? | Compare with the heavy job saving in `results/summary.md` | TO RUN |

## 7. Wrong or missing advice

List every review the agent got wrong during testing. Markers value this.

| Pull request | What the agent said | What was true | Type (false alarm / missed / wrong fix) |
| --- | --- | --- | --- |
| #1 | Flagged the nested loop and the query inside a loop, with correct fixes. Said `average_cost` had no issues | `average_cost` loads the whole CSV into memory to read one column | Missed |
| | | | |

Minimum tests: the planted wasteful file (should find 3 issues), a clean file (should find none), a file with one subtle issue.

## 8. Outside testers

Two people outside the group open a pull request and fill in `user-tests/feedback-form.md`. Summarise what they found here.
