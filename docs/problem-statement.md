# Problem statement

Draft for the group to agree and reword together.

Software build pipelines and machine learning training jobs start the moment code is pushed, whatever the electricity mix is at that time. The carbon cost of each run is invisible to the developers who trigger it, and wasteful code passes review because nobody is checking for energy use. Most of these jobs are not urgent and could wait a few hours for cleaner power. Teams have no simple tool inside their normal workflow that shows the carbon cost, suggests leaner code and moves flexible work to low-carbon windows. The GreenOps-Agent fills that gap inside GitHub, where developers already work, in support of the UK Clean Power 2030 mission and wider 2050 net zero goals.

## Who has this problem

- Developers and ML engineers who trigger heavy jobs many times a day.
- Engineering managers who must report on emissions but cannot see pipeline carbon.
- Organisations with net zero commitments that cover their cloud and data centre use.

## What makes our answer different

- It works inside the pull request, so nobody has to open another tool.
- It combines two levers: less compute (leaner code) and cleaner compute (better timing).
- The AI advises, a fixed rule decides, and a person can always override.
