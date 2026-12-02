// Research → Transparency and review. Drafted by Claude in Bethany's first person from her
// analysis file (Analysis_11.xlsx: "Evolution of Thinking" and "Critical Appraisal & Response"),
// 2 Dec 2026, at her request. Checked for sensitive detail; one row (a book idea) left out.
export const AUDIT: { phase: string; text: string }[] = [
  { phase: 'First gaps filled', text: 'I filled my analysis table from the first three transcripts by close reading. The structure stayed as I had set it up.' },
  { phase: 'First pattern scan', text: 'Before reading the transcripts in depth, I scanned all the word, colour and shape answers. Early patterns appeared: feeling over place, enclosing shapes, and colours with no clear pattern.' },
  { phase: 'Deep reading begins', text: "As transcripts came in, each batch confirmed, complicated or added to those early patterns. Eduardo's transcript turned the one place-named answer into the most important exception." },
  { phase: 'A correction reshapes the coding', text: 'I removed a column built on a wrong assumption and set a rule: no relying on categories at the expense of nuance. Four columns replaced it: find or create, place or feeling, negative case, and settling-in marker.' },
  { phase: 'The columns hold', text: 'New transcripts kept fitting the four columns without needing more. I checked this each time rather than assuming it.' },
  { phase: 'The website forces a choice', text: 'Building the interactive gallery meant coding every word answer into a clear category for the first time.' },
  { phase: 'A new column, defended', text: 'A recurring pattern in childhood homes earned a sixth column, "childhood home structure". Other candidate patterns from the same batch did not meet the bar.' },
  { phase: 'A misattribution corrected', text: "A line I said in an interview was first recorded as the participant's words. Correcting it changed a whole theme: it became evidence that I shared emerging patterns during conversations." },
  { phase: 'Interpretation made visible', text: 'Eduardo was not asked the place-or-feeling question directly. I coded him "place" from my reading of the whole conversation, and marked it with a dashed border and "my read" in the Project Gallery.' },
  { phase: 'The critical turn', text: 'I asked Claude for a critical review of the whole project, through a scientific and a literary lens. It produced coverage figures, named the selection effect in the sample, and flagged bias in how quotes were chosen.' },
  { phase: 'My corrections to the AI', text: 'I corrected two things Claude had inferred wrongly: the pattern-sharing was a structured debrief every participant received, and an early "three levels of home" idea was never an active framework. Both corrections were carried through everywhere.' },
  { phase: 'The structure settles', text: 'The last two participants fitted the existing six columns and themes. This shows analytic sufficiency, not data saturation: in reflexive thematic analysis, themes are my constructions, not objects waiting to be found.' },
];

export const REVIEW: { critique: string; response: string }[] = [
  { critique: '"Nine in ten" sounds more statistical than the design supports.', response: 'I replaced it with exact counts (for example 24 of 26) and stated that the findings describe this self-selected group, not people in general.' },
  { critique: "Reading Eduardo's loss as confirming the pattern was premature.", response: 'I now present his case as open between two readings, without choosing one.' },
  { critique: 'Saying the framework "matured" implies data saturation, which reflexive thematic analysis does not support.', response: 'I changed this to "analytic sufficiency" and explained the difference.' },
  { critique: "The sample's particularity should be framed as part of the design, not only a limitation.", response: 'I reframed it: the project looks at what becomes visible in people who have already disrupted their relationship with place.' },
  { critique: 'My position as an embedded researcher needs analysis, not just disclosure.', response: 'I set out the questions it raises in "My position and reciprocity", and will explore them in my essays.' },
  { critique: 'The setting is part of the finding. Would results differ in a settled population?', response: 'I plan a second cohort: local residents of Siquijor, asked the same questions with the same method and coding.' },
  { critique: '"Both" may hide up to five different theories of how home comes about.', response: 'I broke out the different versions of "both". Framing them as competing theories is future work.' },
  { critique: '"What breaks home" needs texture: what kind of safety, what kind of relationship?', response: 'My coding does not yet sort by type of safety or relationship. I logged this as a next coding pass.' },
  { critique: 'The language finding could open a bigger question: several linguistic homes per person.', response: 'I grounded it in the linguistic relativity literature, including findings that failed to replicate, and logged it for future work.' },
  { critique: 'Childhood home structure may explain other findings.', response: 'Promising but untested: it needs cross-checking against every other code. Logged as my most promising next step.' },
  { critique: 'The fingerprint is a second-order interpretation, not objective data.', response: 'I now say so on this site: each fingerprint is my artistic interpretation.' },
  { critique: 'Romanticising mobility is the biggest risk: who gets to choose a portable home?', response: "I analysed what this group's mobility requires (time, passport, money, health, no caring duties) and what that means for the findings." },
  { critique: 'Keep knowledge, literature and art distinct, so art is never mistaken for evidence.', response: 'I adopted this as a working principle. It shapes the four pieces on this site.' },
  { critique: 'The grief finding needed supporting literature.', response: 'I added Fried (1963) and Fullilove (2004), checked before use.' },
  { critique: 'The language finding needed interpretation, not just reporting.', response: 'I now interpret it through linguistic relativity.' },
  { critique: "Restore the project's original introduction in my own words.", response: 'Done: the report now opens with my original project-plan text.' },
];
