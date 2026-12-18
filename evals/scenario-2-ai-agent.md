# Scenario 2: what an AI agent is, for an SME CEO

Request from the consultant:

"Can you prepare an artifact for Thursday's call with Paul Reed, CEO of Oakline Windows (a manufacturer, 40 employees, custom windows and doors)? He has to understand what an AI agent is, how it really works (not magic), and what it would do in their case on quotes. He is sharp but not technical, and has only seen AI as ChatGPT."

Material (from the discovery call and the estimates made in the session):

- Today a custom quote takes the technical office 3 hours 10 minutes on average: reading the request (email, often with photos or a PDF of the site survey), choosing profiles and glass from the supplier price list, computing sizes and quantities, prices, layout in Word.
- They make about 40 quotes a month. About 6% contain a pricing error discovered later (wrong glass, old price list).
- Proposal: an agent that reads the request, extracts sizes and types (also from the survey photos), checks the current price list and the internal configurator, computes, prepares the draft quote in their format. The technical office reviews and approves: about 25 minutes per quote.
- Pricing errors expected around 1% thanks to the always-current price list and automatic checks (e.g., glass compatible with the profile).
- How an agent works: it receives a goal, reasons about the next step, uses a tool (read a PDF, search the price list, do a calculation), observes the result, decides the next step, until it is done or must ask a person. It has written instructions (like a job description) and access only to the tools we give it.
- Risks and limits to state: unreadable surveys → it asks the technical office; special prices agreed verbally are unknown to it; the quote never goes out without approval.
