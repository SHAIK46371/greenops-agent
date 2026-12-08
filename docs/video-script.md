# Video pitch script

Target length 9:30. The limit is 10:00. Each member voices the part they own. Replace every [bracket] with a real name or a logged number from `results/summary.md`. Say it in your own words. This is a guide, not lines to read out.

## 0:00 to 2:00 The problem (Project Manager)

**On screen:** title slide, then a simple picture of a pipeline running at any hour.

> Hello, we are group [number]. I am [name], the project manager, and with me are [names].
>
> Every time a developer pushes code, machines somewhere start building, testing and sometimes training a model. Those machines run on electricity, and how clean that electricity is changes hour by hour. On the British grid a job run at a bad hour can cause several times the emissions of the same job run at a good hour.
>
> Developers cannot see any of this. The pipeline starts the second they push. Wasteful code gets approved because nobody reviews for energy. And most of these jobs are not urgent. Nobody is waiting for them.
>
> So our question was simple. Can an AI agent sit inside the pull request, where developers already work, and cut both the amount of compute and the carbon in it?

## 2:00 to 4:00 The agentic solution (Lead Developer)

**On screen:** the architecture diagram. Highlight each part as it is named.

> I am [name] and I built the agent. We call it GreenOps-Agent.
>
> When a pull request opens, GitHub Actions starts the agent. The agent is a language model with four tools. It can read the code changes. It can read the live carbon intensity of the grid from the national operator's open API. It can post one review. And it can propose whether the heavy job should run now or wait.
>
> The model chooses which tool to call and in what order. That is what makes it an agent and not a script.
>
> But we did not give the model the final word. Its proposal goes to a small policy check written in plain code. Above 200 grams of CO2 per kilowatt hour, the job is held. It is released when the grid is cleaner, or after twelve hours at most. And any developer can add an urgent label to skip the wait. If the model proposes something the policy disagrees with, the policy wins and says so in the comment.
>
> The agent can comment, label and start a workflow. It cannot merge or change code.

## 4:00 to 8:00 Live demo (Pipeline / DevOps Engineer)

**On screen:** the three clips from `demo-runbook.md`.

> I am [name] and I built the pipeline. Here is a real pull request in our repository.
>
> **Clip 1.** This file builds a sales report. Within about [X] seconds the agent has posted a review. It found [number] problems. Here it says this loop scans every customer for every order, and suggests a dictionary lookup. Here it found a database query inside a loop. Every comment is signed as AI.
>
> **Clip 2.** For this recording we set the grid to a high-carbon state, 350. The agent has held the training job. The comment gives the reading, the threshold and when it will run, and tells the developer how to override it. This run summary is the audit record of the decision.
>
> **Clip 3.** Now the grid is clean, 80. Our release job checks every thirty minutes. It sees the reading, removes the hold and starts the training job. When training ends, the job reports its own energy use on the pull request.

## 8:00 to 9:30 Impact, ethics and limits (Ethics and Testing Officer, then Presentation Lead)

**On screen:** the results table, then the limits slide.

> I am [name]. We measured both levers. Applying the agent's suggested fix cut the report's run time from [X] to [Y] seconds, over [N] runs. Moving the training job from a 350 grid to an 80 grid cuts its estimated emissions by about [Z] percent for the same energy.
>
> We want to be straight about the limits. Our grid data is British, and GitHub's machines may be elsewhere, so these figures show what the scheduling would save on a machine in Britain. Our energy numbers are estimates. And in testing the agent got [number] reviews wrong, which is why a person always decides.
>
> Two testers from outside our group tried it. [One sentence on what they said.]

> I am [name]. Next we would run this on a self-hosted runner in Britain, use regional forecasts, and move jobs between cloud regions. Thank you.

## Recording notes

- Record voice separately in a quiet room and lay it over the clips.
- One idea per slide. Large text.
- Export, then check the length is 10:00 or less.
- List any AI tools used for the script or editing on the AI declaration form.
