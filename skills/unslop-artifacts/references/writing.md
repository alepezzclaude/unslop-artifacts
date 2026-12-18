# Writing the artifact

These rules come from reviewers' corrections on real artifacts over many months, and from the questions readers asked when a page left them guessing. An artifact needs the opposite of a chat message or a quick email, where shorter is better: here the reader needs complete sentences, a few extra words, and no skipped steps.

## Contents

1. The reader starts from zero
2. Complete sentences
3. Titles that state the conclusion
4. Numbers that explain themselves
5. AI formulas and how to rewrite them
6. Keep the kitchen out
7. Facts, estimates and promises
8. Links and references
9. Language and tone
10. What actually gets cut
11. Typography

## 1. The reader starts from zero

The reader did not see the session, and often even the person who asked for the page has not read all of the material. A reader with no context cannot decode compressed, summary-style sentences. Before writing, reread the reader card at the top of the file (see `SKILL.md`) and ask of every paragraph: does this reader already know what I am talking about?

- **Explain non-obvious terms the first time they appear**, in a short aside: "a rank tracker, a tool that records every day where a site ranks on Google for each keyword". Never "the trackers", "the courses" or "the knowledge base" without saying which ones. `scripts/check.py` flags technical terms; pass `--technical-reader` only when the reader really knows the jargon.
- **Always say who says what**: which source, which course, which person, which date. "According to the test on 40 real emails from October, which Tom reviewed one by one", not "tests show".
- **Don't explain what this reader already knows.** Sara, who owns Harbor Travel, does not need to be told what Gmail is; she needs to know that she will find the draft inside the same conversation as the customer's email. An SEO specialist does not need a SERP explained.
- **Context comes before detail**: open with what was done and why, then how it works, then the numbers, then what happens next.

## 2. Complete sentences

Every sentence has a subject, a verb and an object, and says who does what. Bulleted lists are fine when the items are real sentences; they are not fine as a string of fragments.

| Telegraphic | Complete |
|---|---|
| "470 lost, lifecycle Other → Inactive" | "470 contacts had the lifecycle stage 'Other': the workflow moves them to 'Inactive', so they stop landing in campaign lists." |
| "Complaints: no draft, Slack alert" | "When a complaint comes in, the automation writes no draft: it immediately sends Sara a Slack message in the #urgent channel with a summary of the email." |
| "Threshold 0.7 → other" | "When the automation is not sure enough what kind of email it is reading, it files it under 'other' instead of guessing." |
| "Time: 2h → 45-60'" | "Today Tom spends about two hours a day on the shared inbox. With the drafts already written, the estimate is 45 to 60 minutes." |

## 3. Titles that state the conclusion

A section title is a statement: someone who reads only the titles still gets the story. It is what the best-received artifacts have in common.

| Label | Statement |
|---|---|
| "The process" | "Every email arrives with a reply already drafted" |
| "Test results" | "Out of 40 real emails, 34 drafts were ready to send with small edits" |
| "Costs" | "The automation costs less than $5 a month at today's volume" |
| "Current vs. proposed workflow" | "Today a quote takes over three hours; with the agent it would need 25 minutes of review" |
| "Error analysis" | "Most pricing errors start with a discount typed in by hand" |

The page title, on the other hand, is a name (two to four words, per the `artifact-design` rule): "Harbor Travel inbox drafts", not "How the automation works: an explainer for Sara".

## 4. Numbers that explain themselves

Three questions readers ask more than any other: "What does this chart count?", "What period is this?", "And what about the other 6?"

- **Every number carries its period, base and unit in the same sentence**: "In the test on 40 real emails received in October, 34 drafts were ready to send with small edits."
- **Totals add up**, or the difference is explained: "Of the other 6, 4 needed the reply rewritten and 2 were filed under the wrong type."
- **The highlighted number is the result that matters** to this reader (hours freed, errors avoided, dollars), not an intermediate figure. If a number is big on the page, the reader must understand at once why that one.
- **Estimate or measurement, and whose**: "our estimate", "your figure", "measured by Tom during the test".
- **Round the way people talk**: "about 110 hours a month", not "109.67 h/month".
- **Gaps are stated**: if a figure is missing or its source is uncertain, say so plainly instead of hiding it.
- **Analogies are calculated, not evoked**: an abstract number becomes a size the reader can picture, through arithmetic that holds up to questions. At Oakline Windows, 40 quotes a month that each go from 3 hours 10 minutes of work to about 25 minutes of review would free about 110 hours a month (40 × 2 h 45 min). "110 hours a month is almost three weeks of one person's full-time work" (110 / 40), not "a huge amount of time".

## 5. AI formulas and how to rewrite them

These are the signals that make readers say "an AI wrote this". Reviewers flag them again and again, and firmly. `scripts/check.py` catches most of them, but reread the text by hand anyway.

| Formula | Example | Rewrite |
|---|---|---|
| "It's not X, it's Y" antithesis | "The agent isn't a cost, it's an investment." | "The agent would free about 110 hours of quoting work a month, almost three weeks of one person's time." |
| Number slogan, "Three X, one Y" | "Three steps, one platform." | Tell the steps: "The automation reads the email, works out what kind it is and leaves a draft reply in Gmail." |
| Tricolon | "Faster. Smarter. Yours." | One sentence with the fact: "A quote would need about 25 minutes of review instead of more than three hours of work." |
| "Three A, two B, one C" | "Three sources, two filters, one list." | Tell what happens: "The list comes from three sources, and two filters remove the contacts who are already customers." |
| Title with a tail, "X, explained" | "The real cost, explained" | "What the automation really costs" or, better, the conclusion: "The automation costs less than $5 a month" |
| Announcement before the content | "Here's why:", "The thing is,", "The truth is," | Drop the announcement and write the information |
| "Not only... but also" | "It not only saves time, but also reduces errors." | "It would save about 2 hours 45 minutes per quote and bring pricing errors from 6% to about 1%." |
| Rhetorical question | "What if I told you...?", "So what does this mean for you?" | Say the thing |
| Brochure words | "unlock", "seamless", "game-changer", "elevate", "empower", "supercharge", "end-to-end", "tailored solution", "360-degree view" | The specific fact: what happens, with the number or the example |
| Em dashes (`&mdash;`, U+2014) and en dashes (`&ndash;`, U+2013) as a habit | `The draft &mdash; always checked &mdash; goes out` | A comma, colon, period or plain hyphen: "The draft goes out only after a person has checked it." |
| An "In short" box every three paragraphs | | A good statement title and one clear paragraph are enough |

### If the page is in Italian

The bundled checker recognizes these formulas in Italian as well as in English. The Italian forms to watch for:

- the antithesis «non è X, è Y» («Il modello non è un costo, è una risorsa»);
- the number slogan «tre X, un Y» («Tre analisi, un prezzo»);
- «non solo... ma anche»;
- the title tail «X, illustrato», «X, in breve», «X, in sintesi»;
- announcements such as «ecco perché», «ecco come», «il punto è», «la verità è»;
- brochure words: «sblocca», «potenzia», «a 360 gradi», «soluzione su misura», «senza soluzione di continuità».

Italian pages also follow Italian typography and forms of address: low quotes «» for quotations and label names, the typographic apostrophe (l’automazione, not l'automazione), a real ellipsis (…), and the decimal comma (0,7 and 109,67, not 0.7 and 109.67). Use «tu» for the user and close partners, «voi» for a company team, and «Lei» for investors and institutional clients.

## 6. Keep the kitchen out

The "kitchen" is everything behind the scenes: options weighed, fixes, test setups, internal labels, numbered decisions. Material for a client carries only the content. The cutting rule: **drop the justification, keep the sentence the reader needs**. If a piece of the kitchen holds information the reader can use, that information stays, rewritten for them; the rest disappears.

| Session note | On the page |
|---|---|
| "Option B chosen after the 11/12 test (A was auto-send)" | "No email goes out on its own: the automation only writes drafts, and a person on the team sends them, as you asked." |
| "Decision D4: sign-off 'The Harbor Travel team'" | "Replies are signed 'The Harbor Travel team', whoever sends them." |
| "Fixed split thread with In-Reply-To, removed Merge2" | Nothing, or if it is needed: "The draft stays in the same conversation as the customer's email." |
| "Test harness with 40 anonymized emails" | "We tried the automation on 40 real emails received in October, with the customers' details removed." |
| "gpt-5-mini, confidence threshold 0.7" | "An AI model reads the email and works out what kind it is." (Name the model only if the reader is technical.) |
| "To check with legal", "open questions" | Out. Open questions are raised in conversation, or asked of the user before publishing |
| "Data pulled 11/25 at 10:40 AM" | Out, unless the date says when something that matters happened |

Also: no "us vs. them" distinction when it isn't needed; the role instead of the name when the role is what matters ("a person on the team checks"); no glossary at the end if the terms are explained where they appear; no dates other than the day something happened or was decided.

## 7. Facts, estimates and promises

- **Every claim comes from the material.** If the explanation needs a fact you don't have in order to flow (for example, "booking changes also get a draft"), don't write it: verify it, or ask the user.
- **"To be confirmed" is not an answer** when the thing can be found out: find it out before writing.
- **When the work is not agreed or is out of scope**, the tone is illustrative: "an agent could", "it would work like this", "one example of how". Never a promise stated as certain.
- **A proposal states everything it involves**: what gets created (which properties, which lists), what changes for whom, and what is needed from the client.

## 8. Links and references

- **Every object and every source mentioned gets its link**, with readable link text: the workflow, the contact, the list, the email, the video at the right minute, the comment. Never a bare ID.
- **The link opens in the right account**: for Gmail in a specific mailbox, use `https://mail.google.com/mail/u/<address>/#all/<id>`; for HubSpot or another CRM, the right portal or workspace.
- **Links look like links** (color and underline consistent with the brand).
- **`mailto:` and `tel:` links often don't work** inside an artifact: also show the address or number as selectable text.
- **One concrete, clickable example for each case** when the artifact lists categories or problems.

## 9. Language and tone

- Write in the reader's language unless told otherwise. When the readers don't share one language (for example, a team split across two countries), write both versions with a language switch at the top: the same figures, texts duplicated with `lang="en"` and `lang="it"`, and the switch showing one language at a time.
- Choose the register for the reader: formal for investors and institutional clients, plain and direct for a company team, casual for the user and close partners. In languages with a formal and an informal "you", choose deliberately and stay consistent (for Italian, see section 5).
- The tone toward a client is constructive: describe what to do and why, without assigning blame.

## 10. What actually gets cut

Only two things get cut for length:

- text that repeats what the figure already shows clearly (the caption that reads the diagram's labels back);
- explanations that are obvious to this reader.

A third cut has nothing to do with length: internal reasoning and everything listed in section 6 go because they are kitchen, not to save space.

Nothing is cut just to be brief. If a section feels long, ask whether it needs a better figure before you shorten it.

## 11. Typography

- Curly quotes (“ ” and ‘ ’) for quotations and label names, the typographic apostrophe (’), and a real ellipsis (…). For Italian pages, see section 5.
- A non-breaking space between a number and its unit (`40&nbsp;emails`, `25&nbsp;minutes`) and before the last short word of a title.
- `font-variant-numeric: tabular-nums` wherever numbers are compared in a column.
- No all caps for more than three words; `text-wrap: balance` on titles, `text-wrap: pretty` on paragraphs.
- Lines of text around 65 characters; no centered paragraphs longer than three lines; no justified text.
