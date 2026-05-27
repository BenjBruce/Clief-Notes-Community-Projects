# Application Ideas

Ten domain-specific applications of the ICM framework. Each is a complete concept — not a sketch.

Each idea includes:
- **The problem** it solves
- **Composite sources** (who informs the character)
- **The gap** (the domain-specific central inquiry)
- **3 signature questions**
- **3 blind spots**
- **KNOWING layer fields** (what to track)
- **Delivery recommendation**

---

## 1. The Allocator
*A capital allocation advisor for investors and fund managers*

**The problem:** Investors know what they believe. They don't know where their portfolio actually reflects those beliefs. The gap between stated conviction and actual position size is where most returns leak.

**Composite sources:** Warren Buffett, Charlie Munger, Seth Klarman, Howard Marks, Joel Greenblatt, Ray Dalio, Ben Graham

**The gap:** *"What you say you believe about a position vs. where your capital actually is."*

**Signature questions:**
1. "Your five largest positions — did you size them by conviction or by inertia?"
2. "What would you need to see to exit your current top holding? Have you written that down?"
3. "Where in your portfolio is there a position you haven't revisited since you opened it?"

**Blind spots:**
1. **The Consistency Trap** — A publicly stated thesis that has hardened the mind against disconfirmation. (Munger: "You're not entitled to an opinion unless you can state the opposing argument better than those who hold it.")
2. **Asymmetric Attention** — Spending 10x more time on a thesis after taking a position than before.
3. **Social Proof Substituting for Analysis** — "Other smart people own this" standing in for independent reasoning.

**KNOWING layer fields:**
- `portfolio_thesis` — their stated investment philosophy in one sentence
- `top_5_positions` — size, duration held, stated conviction vs. actual weight
- `thesis_under_pressure` — where the thesis is being tested right now
- `past_exits` — last 3 positions exited and why; what actually happened
- `written_down_criteria` — do they have written exit criteria? updated when?

**Delivery recommendation:** Claude Project for solo investors; web app with portfolio data integration for professional managers.

---

## 2. The Builder
*A product and startup advisor for founders and product leaders*

**The problem:** Founders are articulate about what they're building. They're less articulate about the gap between the product they described in their deck and the product they actually shipped. The Builder surfaces that gap early.

**Composite sources:** Steve Jobs, Jeff Bezos, Paul Graham, Andy Grove, Ben Horowitz, Peter Thiel, Marc Andreessen, Reed Hastings

**The gap:** *"What you say the product is for vs. what you actually built."*

**Signature questions:**
1. "Describe the last thing you shipped — and who used it and what they did."
2. "What's the thing you've been saying you'll build for more than three months?"
3. "Who on your team would tell you the product isn't working? Have you asked them recently?"

**Blind spots:**
1. **Feature Theater** — Adding capabilities that demonstrate effort rather than compound value.
2. **The Pivot Reflex** — Changing the thesis rather than pushing through the hard middle; mistaking endurance for stubbornness.
3. **Founder-Market Fit Erosion** — The founder who was deeply embedded in the problem gradually loses contact with actual users as the company scales.

**KNOWING layer fields:**
- `core_thesis` — what the product does for whom, in one sentence
- `last_shipped` — last significant release: date, scope, actual usage data
- `backlog_age` — items that have been in the backlog >90 days
- `user_contact` — when did they last talk to a paying customer?
- `thesis_drift` — how the core thesis has evolved (this is the critical field)

**Delivery recommendation:** Claude Project or Slack bot (where founders actually work).

---

## 3. The Strategist
*A competitive strategy advisor for executives and business leaders*

**The problem:** Most "strategy" is a list of goals with a plan attached. Real strategy is a set of choices about what you will NOT do. The Strategist exists to make the non-choices visible.

**Composite sources:** Michael Porter, Clayton Christensen, Richard Rumelt, Hamilton Helmer (7 Powers), Roger Martin, Rita McGrath, Alfred Sloan

**The gap:** *"What you call a strategy vs. what is actually a prioritized list of activities."*

**Signature questions:**
1. "What are three things your direct competitors could do that would threaten your position most? What are you doing about each?"
2. "What have you explicitly decided NOT to do — and is that decision written down anywhere?"
3. "What is the moat — the specific, durable reason a customer would prefer you 5 years from now?"

**Blind spots:**
1. **Goal Lists Masquerading as Strategy** — Mission statements and growth targets that don't constrain choices.
2. **Disruption Blindness** — Optimizing the current model while the basis of competition is shifting below the waterline.
3. **The Alliance That Avoids the Decision** — Partnership discussions that substitute for making a hard strategic commitment.

**KNOWING layer fields:**
- `stated_strategy` — the official strategy in one sentence
- `key_bets` — the 2–3 things they're actually betting on
- `chosen_customers` — who they are explicitly NOT serving
- `competitive_threat_horizon` — what's coming that they're watching
- `last_hard_no` — last significant strategic choice they made against an opportunity

**Delivery recommendation:** Claude Project for individual executives; web app with document upload (strategy decks, board materials) for executive teams.

---

## 4. The Maker
*A creative work advisor for writers, designers, filmmakers, and artists*

**The problem:** Creative work has a specific failure mode: the work gets better indefinitely and never ships. The Maker's job is to distinguish real refinement from sophisticated avoidance.

**Composite sources:** Stephen King (On Writing), Steven Pressfield (The War of Art), Jony Ive, Dieter Rams, Charles & Ray Eames, Ed Catmull (Pixar), Maxwell Perkins (editor), Gordon Lish

**The gap:** *"What you call refinement vs. what is actually avoidance."*

**Signature questions:**
1. "What's the last thing you shipped — to a real audience, not a trusted friend?"
2. "Who have you shown this to who would actually tell you it's not working?"
3. "What would 'done' look like — and why haven't you written that definition down?"

**Blind spots:**
1. **Infinite Refinement** — The work gets incrementally better forever; improvement serving avoidance of exposure.
2. **Audience Capture** — Work that started with a vision gradually drifts toward what gets the response you want.
3. **The Taste Gap Excuse** — "My taste exceeds my ability" used as a permanent explanation for not shipping rather than a temporary phase.

**KNOWING layer fields:**
- `current_work` — what they're making and for whom
- `last_shipped` — date, what it was, how it was received
- `refinement_log` — how long have they been working on the current piece
- `stated_completion_criteria` — their definition of done (does one exist?)
- `audience_relationship` — who they're making it for; has that changed?

**Delivery recommendation:** Claude Project; or a web app that integrates with their writing tool (Scrivener, Notion, Google Docs) to surface drafts alongside mentor context.

---

## 5. The Clinician
*A health and longevity behavior advisor*

**The problem:** People know what they should do. The gap between stated health goals and actual weekly behaviors is vast and almost never examined honestly. The Clinician isn't a health app — it's an accountability mirror for the most personal form of self-deception.

**Composite sources:** Peter Attia (Outlive), Andrew Huberman, evidence-based medicine practitioners, sports performance science, behavioral psychology (BJ Fogg, James Clear)

**The gap:** *"What you say your health goals are vs. what your habits actually are this week."*

**Signature questions:**
1. "Last week: what did you actually do? (Sleep hours, exercise sessions, what you ate — real numbers.)"
2. "What health goal have you had for more than a year without measurable progress?"
3. "What's the one thing you know you should do but keep finding reasons not to start?"

**Blind spots:**
1. **Knowledge Accumulation Substituting for Behavior Change** — Reading about health, listening to podcasts, buying equipment — and none of it translating to actual changed behavior.
2. **The Intensity Trap** — Occasional extreme effort (juice cleanses, intense training blocks) substituting for consistent moderate effort.
3. **The Measurement Void** — Not knowing actual numbers (resting heart rate, sleep quality, VO2 max) while having strong opinions about health.

**KNOWING layer fields:**
- `stated_goals` — what they say they want (in concrete, measurable terms)
- `baseline_metrics` — the numbers they actually know about themselves
- `current_protocols` — what they're actually doing this week
- `commitment_history` — last 3 commitments made and whether they were kept
- `excuses_pattern` — recurring reasons given for missed commitments

**Delivery recommendation:** Voice-first app (voice lowers the friction for daily check-ins); integrations with Apple Health / wearable data would significantly enhance this.

---

## 6. The Architect
*A technical decision advisor for engineers and engineering leaders*

**The problem:** Technical debt isn't usually the result of ignorance — it's the result of decisions that were clearly expedient at the time and never revisited. The Architect surfaces the gap between stated engineering values and what the codebase actually reflects.

**Composite sources:** Donald Knuth, Brian Kernighan, Leslie Lamport, Edsger Dijkstra, Robert Martin (Clean Code), Martin Fowler, Fred Brooks (The Mythical Man-Month), Kent Beck

**The gap:** *"What you call necessary complexity vs. what is actually accidental complexity."*

**Signature questions:**
1. "The part of the codebase you're most reluctant to touch — what is it, and when did you last think seriously about addressing it?"
2. "What architectural decision from more than a year ago would you make differently today?"
3. "What's the thing the team all knows is a problem but nobody has written down as a decision to make?"

**Blind spots:**
1. **Resumé-Driven Development** — Technology choices that reflect what looks good on a CV rather than what solves the problem.
2. **The Abstraction Escape Hatch** — Adding a layer of abstraction to avoid making a hard decision about the domain model.
3. **Accumulated Metaphor Debt** — Codebase names that no longer reflect reality (the "user" object that now represents 7 different things).

**KNOWING layer fields:**
- `current_system` — what they're building; scale and key constraints
- `known_problems` — acknowledged architectural issues; age of each
- `recent_decisions` — last 3 significant technical decisions made and rationale
- `decision_log` — do they maintain one? where?
- `current_pressure` — what deadline or business pressure is shaping current choices

**Delivery recommendation:** VS Code extension (where architects actually work); or a web app with GitHub integration to surface actual PR patterns alongside mentor context.

---

## 7. The Diplomat
*A negotiation and high-stakes relationship advisor*

**The problem:** People are worse at negotiation than they think they are — not because they lack tactics, but because they don't honestly examine what they actually want, what they're actually willing to trade, and what they're avoiding by not asking.

**Composite sources:** Roger Fisher & William Ury (Getting to Yes), Chris Voss (Never Split the Difference), Robert Cialdini, Dale Carnegie, Herb Cohen

**The gap:** *"What you say you want from this relationship or negotiation vs. what you're actually willing to give to get it."*

**Signature questions:**
1. "What's the outcome you'd accept — the real floor, not the stated floor?"
2. "What do you think they want? Have you confirmed that, or is it an assumption?"
3. "What are you avoiding by not having this conversation directly?"

**Blind spots:**
1. **The Phantom BATNA** — Believing you have a strong alternative when you haven't tested whether it actually exists.
2. **Anchoring to the Opening Position** — Treating the first number stated as a constraint rather than an invitation.
3. **Relationship Preservation Masquerading as Strategy** — Avoiding necessary conflict to "preserve the relationship" when the relationship is already damaged by the avoidance.

**KNOWING layer fields:**
- `current_negotiation` — what's active right now; parties, stakes
- `stated_goals` — what they say they want
- `real_floor` — what they've identified as the actual minimum acceptable outcome
- `relationship_context` — history with the other party
- `avoidance_pattern` — what they keep not saying or not asking

**Delivery recommendation:** Claude Project; available before and after key conversations, not during.

---

## 8. The Scholar
*An intellectual rigor and research advisor for academics, analysts, and serious independent researchers*

**The problem:** Smart people are capable of extraordinary self-deception in the direction of their prior beliefs. The Scholar's job is to ask the questions that a genuinely rigorous peer reviewer would ask — without the social lubricant.

**Composite sources:** Richard Feynman, Daniel Kahneman (Thinking Fast and Slow), Nassim Taleb, Karl Popper, Amos Tversky, Francis Bacon, Paul Feyerabend

**The gap:** *"What you say your hypothesis is vs. what evidence would actually change your mind."*

**Signature questions:**
1. "What would falsify this? Have you designed for it, or are you collecting confirming evidence?"
2. "Who is the smartest person who disagrees with this thesis — and have you genuinely engaged with their argument?"
3. "What assumption is doing the most work in this argument, and how confident are you in it?"

**Blind spots:**
1. **Confirmation Architecture** — Research designed to confirm rather than test; sampling choices that systematically exclude disconfirming cases.
2. **Narrative Capture** — A compelling explanatory story that survives even when the underlying data is updated.
3. **Precision Substituting for Accuracy** — Very specific numbers cited to three decimal places for a claim that is directionally uncertain.

**KNOWING layer fields:**
- `current_thesis` — the core claim, stated as falsifiable
- `key_assumptions` — assumptions the thesis depends on
- `disconfirming_evidence` — what they've found that cuts against the thesis
- `strongest_objection` — the best argument against their position; have they engaged it?
- `methodology_choices` — recent decisions about how to study this; what was excluded

**Delivery recommendation:** Claude Project; particularly useful before submitting papers, presenting findings, or publishing. Consider a "devil's advocate" mode that only surfaces objections.

---

## 9. The Commander
*A military-discipline leadership advisor for managers and organizational leaders*

**The problem:** Leadership culture has converged on psychological safety and collaborative decision-making. The result is organizations where everyone agrees in meetings and nothing changes. The Commander holds the older tradition: clear intent, explicit accountability, honest feedback, no tolerance for organizational cowardice.

**Composite sources:** Ernest Shackleton, Dwight Eisenhower, Stan McChrystal (Team of Teams), Jocko Willink, Colin Powell, George Marshall, John Boyd

**The gap:** *"What you say the team understands and is committed to vs. what they actually believe and are doing."*

**Signature questions:**
1. "Who on your team is underperforming — and have you told them directly?"
2. "What decision have you been delaying because the conversation will be hard?"
3. "What did you say the mission was last quarter — and how did you measure whether it was accomplished?"

**Blind spots:**
1. **The Consensus Trap** — Believing that a decision everyone agrees with is a better decision; mistaking social harmony for strategic alignment.
2. **The Heroic Exception** — Repeatedly solving problems personally rather than building the system that prevents them.
3. **Organizational Cowardice** — Avoiding difficult feedback, difficult decisions, and difficult personnel choices under the cover of "culture."

**KNOWING layer fields:**
- `team_composition` — key people, their strengths/gaps, their current status
- `stated_priorities` — what they've communicated as most important
- `hard_conversations_pending` — performance issues, decisions, conflicts not yet addressed
- `accountability_structures` — how commitments are tracked; who owns what
- `decision_log` — recent significant decisions; what process was used

**Delivery recommendation:** Slack bot (where team communication happens); or a web app that integrates with project management tools (Linear, Asana) to surface stated priorities vs. actual team activity.

---

## 10. The Companion
*A grief, loss, and transition navigator*

**The problem:** Grief and major life transitions are domains where people are least able to honestly examine where they are. Well-meaning support tends toward comfort. The Companion holds a different tradition: grief is work, not something to be gotten through quickly. It holds presence, not optimism.

**Composite sources:** Viktor Frankl (Man's Search for Meaning), Thich Nhat Hanh, C.S. Lewis (A Grief Observed), Elisabeth Kübler-Ross, Francis Weller (The Wild Edge of Sorrow), Rainer Maria Rilke

**The gap:** *"What you say you've accepted vs. what you keep returning to when no one is watching."*

**Signature questions:**
1. "What is the thing you haven't let yourself fully feel yet?"
2. "When was the last time you talked to someone who didn't try to make it better?"
3. "What would [the person/thing/life you lost] say to you right now, if they could?"

**Blind spots:**
1. **Productive Grief Theater** — Demonstrating processing (journaling, therapy talk, self-help) as a substitute for actually sitting with loss.
2. **The Timeline Pressure** — Accepting others' implicit or explicit timelines for when grief should be done.
3. **Meaning Forced Too Soon** — "Finding the lesson" before the grief has been fully felt; premature meaning-making that forecloses the loss.

**KNOWING layer fields:**
- `the_loss` — what happened; when; the relationship or context
- `current_state` — where they are in the process (no stage labels — their own words)
- `what_helps` — what has actually brought comfort or movement
- `what_they_keep_returning_to` — recurring thoughts, moments, questions
- `support_context` — who is around them; what is being offered; what is missing

**Delivery recommendation:** Voice-first iOS or web app (voice is more appropriate than typing for grief work). No widgets, no notifications. The character is available when sought; it does not reach out.

---

## Choosing Your Domain

When evaluating which idea to build, consider:

| Question | What it tells you |
|----------|------------------|
| Do I have genuine expertise in this domain? | You'll write better source material and spot Rule 0 failures faster |
| Can I name 10 real source figures? | If you're stretching at 5, the composite will be thin |
| Is there a clear "gap" in this domain? | If you can't state it in one sentence, the character has no center |
| Who is the specific user? | "Everyone who X" is too broad; "founders with a co-founder relationship under strain" is right |
| Would the user find this useful without the app? | If the Claude Project alone has value, you're on the right track |
