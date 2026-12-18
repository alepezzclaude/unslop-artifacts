# Scenario 1: an automation explained to a non-technical owner

Request from the consultant, at the end of a long working session:

"OK, now make me an artifact to show Sara (owner of Harbor Travel, a 6-person travel agency, not technical) explaining how the email-reply automation works and what changes for her and the team. I'm presenting it to her on a call on Monday."

Session notes (what was built and decided in the previous hours; Sara has not seen them):

- n8n workflow "harbor-drafts" v3, on the agency's n8n server. Gmail trigger every 2 minutes on the info@harbortravel inbox.
- "Classify" node (gpt-5-mini): 5 categories = quote request, booking change, complaint, supplier, other. Confidence threshold 0.7: below it the email goes to "other".
- Option B chosen after the 11/12 test (A was replying automatically; B = draft only in Gmail, a person sends it). Sara had asked that no email goes out without a human check.
- For quote requests the "Catalog" node reads the Google Sheet "Price list 2027" (packages, prices, dates) and the draft proposes 2-3 packages that fit the dates and budget mentioned in the email.
- Complaints do not get a draft: Sara gets a Slack notification in #urgent with a summary.
- Broken-thread fix (replies landed outside the thread) solved with the In-Reply-To header. Removed node Merge2.
- Test harness with 40 real anonymized October emails: 34/40 drafts judged "sendable with small edits" by Tom (who answers the inbox today), 4 to rewrite, 2 misclassified (supplier read as quote request).
- Today Tom spends about 2 hours a day on info@ (about 35 emails a day, half of them quote requests). Estimate with drafts: 45-60 minutes a day.
- Cost: about 0.4 cents per email in model fees, under 5 euros a month at current volumes. n8n already included in the agency's existing plan.
- To do: Gmail label "Draft ready" to find them fast; 30-minute training for Tom; two-week trial then a review together.
- Decision D4: drafts are signed "The Harbor Travel team", not with the person's name.
